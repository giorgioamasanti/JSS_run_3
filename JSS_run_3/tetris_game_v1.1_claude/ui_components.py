"""
UI components for Tetris game including buttons, panels, and menus.
"""

import pygame
from constants import *


class Button:
    """A clickable button."""
    
    def __init__(self, x, y, width, height, text, callback=None):
        """
        Initialize a button.
        
        Args:
            x, y: Position
            width, height: Size
            text: Button label
            callback: Function to call when clicked
        """
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.callback = callback
        self.hovered = False
        self.enabled = True
    
    def handle_event(self, event):
        """
        Handle mouse events.
        
        Args:
            event: Pygame event
            
        Returns:
            Boolean indicating if button was clicked
        """
        if not self.enabled:
            return False
        
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                if self.callback:
                    self.callback()
                return True
        
        return False
    
    def draw(self, surface, font):
        """
        Draw the button.
        
        Args:
            surface: Pygame surface to draw on
            font: Pygame font for text
        """
        # Choose color based on state
        if not self.enabled:
            color = DARK_GRAY
            text_color = GRAY
        elif self.hovered:
            color = LIGHT_GRAY
            text_color = BLACK
        else:
            color = GRAY
            text_color = WHITE
        
        # Draw button rectangle
        pygame.draw.rect(surface, color, self.rect)
        pygame.draw.rect(surface, WHITE, self.rect, 2)
        
        # Draw text
        text_surface = font.render(self.text, True, text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)


class ControlPanel:
    """Panel with game controls and information."""
    
    def __init__(self, x, y, width, game_controller):
        """
        Initialize control panel.
        
        Args:
            x, y: Position
            width: Panel width
            game_controller: Reference to GameController
        """
        self.x = x
        self.y = y
        self.width = width
        self.controller = game_controller
        
        # Create buttons
        button_width = width - 20
        button_height = 40
        button_x = x + 10
        
        self.start_button = Button(
            button_x, y + 50, button_width, button_height,
            "Start", self.on_start
        )
        
        self.pause_button = Button(
            button_x, y + 100, button_width, button_height,
            "Pause", self.on_pause
        )
        
        self.reset_button = Button(
            button_x, y + 150, button_width, button_height,
            "Reset", self.on_reset
        )
        
        self.settings_button = Button(
            button_x, y + 200, button_width, button_height,
            "Settings", self.on_settings
        )
        
        self.high_scores_button = Button(
            button_x, y + 250, button_width, button_height,
            "High Scores", self.on_high_scores
        )
        
        self.buttons = [
            self.start_button,
            self.pause_button,
            self.reset_button,
            self.settings_button,
            self.high_scores_button
        ]
    
    def on_start(self):
        """Handle start button click."""
        self.controller.start_game()
    
    def on_pause(self):
        """Handle pause button click."""
        self.controller.toggle_pause()
    
    def on_reset(self):
        """Handle reset button click."""
        self.controller.reset_game()
    
    def on_settings(self):
        """Handle settings button click."""
        self.controller.show_settings()
    
    def on_high_scores(self):
        """Handle high scores button click."""
        self.controller.show_high_scores()
    
    def update_buttons(self):
        """Update button states based on game state."""
        state = self.controller.game_state.status
        
        if state == 'ready':
            self.start_button.enabled = True
            self.start_button.text = "Start"
            self.pause_button.enabled = False
        elif state == 'playing':
            self.start_button.enabled = False
            self.pause_button.enabled = True
            self.pause_button.text = "Pause"
        elif state == 'paused':
            self.start_button.enabled = False
            self.pause_button.enabled = True
            self.pause_button.text = "Resume"
        elif state == 'game_over':
            self.start_button.enabled = True
            self.start_button.text = "New Game"
            self.pause_button.enabled = False
    
    def handle_event(self, event):
        """
        Handle events for all buttons.
        
        Args:
            event: Pygame event
        """
        for button in self.buttons:
            button.handle_event(event)
    
    def draw(self, surface, font, title_font):
        """
        Draw the control panel.
        
        Args:
            surface: Pygame surface
            font: Regular font
            title_font: Larger font for titles
        """
        # Update button states
        self.update_buttons()
        
        # Draw title
        title = title_font.render("Controls", True, WHITE)
        surface.blit(title, (self.x + 10, self.y + 10))
        
        # Draw buttons
        for button in self.buttons:
            button.draw(surface, font)
        
        # Draw score and status info
        info_y = self.y + 320
        
        score_text = font.render(f"Score: {self.controller.game_state.score}", True, WHITE)
        surface.blit(score_text, (self.x + 10, info_y))
        
        level_text = font.render(f"Level: {self.controller.game_state.level}", True, WHITE)
        surface.blit(level_text, (self.x + 10, info_y + 30))
        
        lines_text = font.render(f"Lines: {self.controller.game_state.lines_cleared}", True, WHITE)
        surface.blit(lines_text, (self.x + 10, info_y + 60))
        
        # Session high score
        session_high = self.controller.high_score_manager.get_session_high()
        session_text = font.render(f"Session High: {session_high}", True, WHITE)
        surface.blit(session_text, (self.x + 10, info_y + 90))
        
        # Game status
        status_y = info_y + 140
        status = self.controller.game_state.status.upper().replace('_', ' ')
        status_text = font.render(f"Status: {status}", True, WHITE)
        surface.blit(status_text, (self.x + 10, status_y))


class SettingsMenu:
    """Settings menu overlay."""
    
    def __init__(self, audio_manager):
        """
        Initialize settings menu.
        
        Args:
            audio_manager: Reference to AudioManager
        """
        self.audio_manager = audio_manager
        self.visible = False
        
        # Menu dimensions
        self.width = 400
        self.height = 350
        self.x = (WINDOW_WIDTH - self.width) // 2
        self.y = (WINDOW_HEIGHT - self.height) // 2
        
        # Close button
        self.close_button = Button(
            self.x + self.width - 110, self.y + 10,
            100, 40, "Close", self.close
        )
        
        # Music toggle button
        self.music_button = Button(
            self.x + 50, self.y + 80,
            300, 40, "Music: ON", self.toggle_music
        )
        
        # SFX toggle button
        self.sfx_button = Button(
            self.x + 50, self.y + 140,
            300, 40, "Sound FX: ON", self.toggle_sfx
        )
        
        # Volume slider properties
        self.music_slider_x = self.x + 50
        self.music_slider_y = self.y + 200
        self.music_slider_width = 300
        self.music_slider_height = 20
        self.music_slider_dragging = False
        
        self.sfx_slider_x = self.x + 50
        self.sfx_slider_y = self.y + 260
        self.sfx_slider_width = 300
        self.sfx_slider_height = 20
        self.sfx_slider_dragging = False
    
    def show(self):
        """Show the settings menu."""
        self.visible = True
    
    def close(self):
        """Close the settings menu."""
        self.visible = False
    
    def toggle_music(self):
        """Toggle background music."""
        self.audio_manager.toggle_music()
    
    def toggle_sfx(self):
        """Toggle sound effects."""
        self.audio_manager.toggle_sfx()
    
    def handle_event(self, event):
        """
        Handle events.
        
        Args:
            event: Pygame event
        """
        if not self.visible:
            return
        
        self.close_button.handle_event(event)
        self.music_button.handle_event(event)
        self.sfx_button.handle_event(event)
        
        # Handle volume sliders
        if event.type == pygame.MOUSEBUTTONDOWN:
            # Check music slider
            music_rect = pygame.Rect(
                self.music_slider_x, self.music_slider_y,
                self.music_slider_width, self.music_slider_height
            )
            if music_rect.collidepoint(event.pos):
                self.music_slider_dragging = True
                self.update_music_volume(event.pos[0])
            
            # Check SFX slider
            sfx_rect = pygame.Rect(
                self.sfx_slider_x, self.sfx_slider_y,
                self.sfx_slider_width, self.sfx_slider_height
            )
            if sfx_rect.collidepoint(event.pos):
                self.sfx_slider_dragging = True
                self.update_sfx_volume(event.pos[0])
        
        elif event.type == pygame.MOUSEBUTTONUP:
            self.music_slider_dragging = False
            self.sfx_slider_dragging = False
        
        elif event.type == pygame.MOUSEMOTION:
            if self.music_slider_dragging:
                self.update_music_volume(event.pos[0])
            if self.sfx_slider_dragging:
                self.update_sfx_volume(event.pos[0])
    
    def update_music_volume(self, mouse_x):
        """Update music volume based on slider position."""
        relative_x = mouse_x - self.music_slider_x
        volume = max(0.0, min(1.0, relative_x / self.music_slider_width))
        self.audio_manager.set_music_volume(volume)
    
    def update_sfx_volume(self, mouse_x):
        """Update SFX volume based on slider position."""
        relative_x = mouse_x - self.sfx_slider_x
        volume = max(0.0, min(1.0, relative_x / self.sfx_slider_width))
        self.audio_manager.set_sfx_volume(volume)
    
    def draw(self, surface, font, title_font):
        """
        Draw the settings menu.
        
        Args:
            surface: Pygame surface
            font: Regular font
            title_font: Title font
        """
        if not self.visible:
            return
        
        # Draw semi-transparent background
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        surface.blit(overlay, (0, 0))
        
        # Draw menu background
        menu_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        pygame.draw.rect(surface, DARK_GRAY, menu_rect)
        pygame.draw.rect(surface, WHITE, menu_rect, 3)
        
        # Draw title
        title = title_font.render("Settings", True, WHITE)
        surface.blit(title, (self.x + 20, self.y + 20))
        
        # Update button text
        self.music_button.text = f"Music: {'ON' if self.audio_manager.is_music_enabled() else 'OFF'}"
        self.sfx_button.text = f"Sound FX: {'ON' if self.audio_manager.is_sfx_enabled() else 'OFF'}"
        
        # Draw buttons
        self.close_button.draw(surface, font)
        self.music_button.draw(surface, font)
        self.sfx_button.draw(surface, font)
        
        # Draw volume sliders
        # Music volume slider
        label = font.render("Music Volume:", True, WHITE)
        surface.blit(label, (self.music_slider_x, self.music_slider_y - 25))
        
        slider_rect = pygame.Rect(
            self.music_slider_x, self.music_slider_y,
            self.music_slider_width, self.music_slider_height
        )
        pygame.draw.rect(surface, GRAY, slider_rect)
        pygame.draw.rect(surface, WHITE, slider_rect, 2)
        
        music_fill_width = int(self.music_slider_width * self.audio_manager.music_volume)
        fill_rect = pygame.Rect(
            self.music_slider_x, self.music_slider_y,
            music_fill_width, self.music_slider_height
        )
        pygame.draw.rect(surface, GREEN, fill_rect)
        
        # SFX volume slider
        label = font.render("SFX Volume:", True, WHITE)
        surface.blit(label, (self.sfx_slider_x, self.sfx_slider_y - 25))
        
        slider_rect = pygame.Rect(
            self.sfx_slider_x, self.sfx_slider_y,
            self.sfx_slider_width, self.sfx_slider_height
        )
        pygame.draw.rect(surface, GRAY, slider_rect)
        pygame.draw.rect(surface, WHITE, slider_rect, 2)
        
        sfx_fill_width = int(self.sfx_slider_width * self.audio_manager.sfx_volume)
        fill_rect = pygame.Rect(
            self.sfx_slider_x, self.sfx_slider_y,
            sfx_fill_width, self.sfx_slider_height
        )
        pygame.draw.rect(surface, GREEN, fill_rect)


class HighScoreDisplay:
    """High score display overlay."""
    
    def __init__(self, high_score_manager):
        """
        Initialize high score display.
        
        Args:
            high_score_manager: Reference to HighScoreManager
        """
        self.high_score_manager = high_score_manager
        self.visible = False
        
        # Menu dimensions
        self.width = 400
        self.height = 500
        self.x = (WINDOW_WIDTH - self.width) // 2
        self.y = (WINDOW_HEIGHT - self.height) // 2
        
        # Close button
        self.close_button = Button(
            self.x + self.width - 110, self.y + 10,
            100, 40, "Close", self.close
        )
    
    def show(self):
        """Show the high scores display."""
        self.visible = True
    
    def close(self):
        """Close the high scores display."""
        self.visible = False
    
    def handle_event(self, event):
        """
        Handle events.
        
        Args:
            event: Pygame event
        """
        if not self.visible:
            return
        
        self.close_button.handle_event(event)
    
    def draw(self, surface, font, title_font):
        """
        Draw the high scores display.
        
        Args:
            surface: Pygame surface
            font: Regular font
            title_font: Title font
        """
        if not self.visible:
            return
        
        # Draw semi-transparent background
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        surface.blit(overlay, (0, 0))
        
        # Draw menu background
        menu_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        pygame.draw.rect(surface, DARK_GRAY, menu_rect)
        pygame.draw.rect(surface, WHITE, menu_rect, 3)
        
        # Draw title
        title = title_font.render("High Scores", True, WHITE)
        surface.blit(title, (self.x + 20, self.y + 20))
        
        # Draw close button
        self.close_button.draw(surface, font)
        
        # Draw scores
        scores = self.high_score_manager.get_top_scores()
        y_offset = self.y + 80
        
        if not scores:
            no_scores = font.render("No high scores yet!", True, WHITE)
            surface.blit(no_scores, (self.x + 50, y_offset))
        else:
            for i, score_entry in enumerate(scores):
                rank_text = f"{i + 1}."
                score_text = f"{score_entry['score']}"
                date_text = score_entry['date']
                
                # Draw rank
                rank_surface = font.render(rank_text, True, WHITE)
                surface.blit(rank_surface, (self.x + 30, y_offset))
                
                # Draw score
                score_surface = font.render(score_text, True, WHITE)
                surface.blit(score_surface, (self.x + 80, y_offset))
                
                # Draw date
                date_surface = font.render(date_text, True, GRAY)
                surface.blit(date_surface, (self.x + 200, y_offset))
                
                y_offset += 35
