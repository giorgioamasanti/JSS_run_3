"""
GameController - Main game logic coordinator.
"""

import pygame
from grid import Grid
from game_state import GameState
from randomizer import Randomizer
from audio_manager import AudioManager
from high_score_manager import HighScoreManager
from ui_components import ControlPanel, SettingsMenu, HighScoreDisplay
from constants import SOFT_DROP_SPEED


class GameController:
    """Coordinates all game logic and modules."""
    
    def __init__(self):
        """Initialize game controller."""
        # Core game components
        self.grid = Grid()
        self.game_state = GameState()
        self.randomizer = Randomizer()
        self.audio_manager = AudioManager()
        self.high_score_manager = HighScoreManager()
        
        # UI components
        from constants import PANEL_X, PANEL_WIDTH
        self.control_panel = ControlPanel(PANEL_X, 50, PANEL_WIDTH, self)
        self.settings_menu = SettingsMenu(self.audio_manager)
        self.high_score_display = HighScoreDisplay(self.high_score_manager)
        
        # Game pieces
        self.current_piece = None
        self.next_piece = None
        
        # Timing
        self.last_fall_time = 0
        self.fall_speed = self.game_state.get_fall_speed()
        
        # Try to play background music
        try:
            self.audio_manager.play_music('audio/background.mp3')
        except:
            pass
    
    def start_game(self):
        """Start a new game or resume from ready state."""
        if self.game_state.is_ready() or self.game_state.is_game_over():
            # Start new game
            self.reset_game()
            self.game_state.start_game()
            self.spawn_new_piece()
        elif self.game_state.is_paused():
            self.game_state.resume_game()
    
    def toggle_pause(self):
        """Toggle pause state."""
        self.game_state.toggle_pause()
    
    def reset_game(self):
        """Reset the game to initial state."""
        self.grid.reset()
        self.game_state.reset()
        self.randomizer.reset()
        self.current_piece = None
        self.next_piece = None
        self.last_fall_time = 0
    
    def show_settings(self):
        """Show settings menu."""
        self.settings_menu.show()
    
    def show_high_scores(self):
        """Show high scores display."""
        self.high_score_display.show()
    
    def spawn_new_piece(self):
        """Spawn a new tetromino piece."""
        if self.next_piece is None:
            self.current_piece = self.randomizer.get_next_piece()
        else:
            self.current_piece = self.next_piece
        
        self.next_piece = self.randomizer.get_next_piece()
        
        # Check for game over
        if self.grid.is_game_over(self.current_piece):
            self.game_state.end_game()
            self.audio_manager.play_sound('game_over')
            # Save score
            self.high_score_manager.save_score(self.game_state.score)
            self.current_piece = None
    
    def move_piece(self, dx, dy):
        """
        Attempt to move the current piece.
        
        Args:
            dx: Horizontal movement
            dy: Vertical movement
            
        Returns:
            Boolean indicating if move was successful
        """
        if not self.current_piece:
            return False
        
        # Create a copy and try the move
        test_piece = self.current_piece.copy()
        test_piece.move(dx, dy)
        
        if self.grid.is_valid_position(test_piece.get_cells()):
            self.current_piece.move(dx, dy)
            if dx != 0:
                self.audio_manager.play_sound('move')
            return True
        
        return False
    
    def rotate_piece(self, clockwise=True):
        """
        Attempt to rotate the current piece.
        
        Args:
            clockwise: Boolean for rotation direction
            
        Returns:
            Boolean indicating if rotation was successful
        """
        if not self.current_piece:
            return False
        
        # Create a copy and try the rotation
        test_piece = self.current_piece.copy()
        if clockwise:
            test_piece.rotate_cw()
        else:
            test_piece.rotate_ccw()
        
        # Try basic rotation
        if self.grid.is_valid_position(test_piece.get_cells()):
            if clockwise:
                self.current_piece.rotate_cw()
            else:
                self.current_piece.rotate_ccw()
            self.audio_manager.play_sound('rotate')
            return True
        
        # Try wall kicks (move left or right to make rotation fit)
        for kick in [-1, 1, -2, 2]:
            test_piece_kick = self.current_piece.copy()
            if clockwise:
                test_piece_kick.rotate_cw()
            else:
                test_piece_kick.rotate_ccw()
            test_piece_kick.move(kick, 0)
            
            if self.grid.is_valid_position(test_piece_kick.get_cells()):
                if clockwise:
                    self.current_piece.rotate_cw()
                else:
                    self.current_piece.rotate_ccw()
                self.current_piece.move(kick, 0)
                self.audio_manager.play_sound('rotate')
                return True
        
        return False
    
    def hard_drop(self):
        """Drop the piece instantly to the bottom."""
        if not self.current_piece:
            return
        
        # Keep moving down until it can't
        while self.move_piece(0, 1):
            pass
        
        # Lock the piece
        self.lock_piece()
    
    def lock_piece(self):
        """Lock the current piece in place and spawn a new one."""
        if not self.current_piece:
            return
        
        # Place piece on grid
        self.grid.place_piece(self.current_piece)
        self.audio_manager.play_sound('drop')
        
        # Clear rows
        rows_cleared = self.grid.clear_full_rows()
        if rows_cleared > 0:
            self.game_state.add_lines(rows_cleared)
            self.audio_manager.play_sound('clear')
            # Update fall speed
            self.fall_speed = self.game_state.get_fall_speed()
        
        # Spawn new piece
        self.spawn_new_piece()
    
    def update(self, current_time):
        """
        Update game state.
        
        Args:
            current_time: Current time in milliseconds
        """
        if not self.game_state.is_playing():
            return
        
        if not self.current_piece:
            return
        
        # Auto-fall logic
        if current_time - self.last_fall_time >= self.fall_speed:
            self.last_fall_time = current_time
            
            # Try to move down
            if not self.move_piece(0, 1):
                # Can't move down, lock the piece
                self.lock_piece()
    
    def handle_action(self, action):
        """
        Handle a game action from input.
        
        Args:
            action: String action name
        """
        if action == 'pause':
            self.toggle_pause()
        
        elif self.game_state.is_playing():
            if action == 'move_left':
                self.move_piece(-1, 0)
            elif action == 'move_right':
                self.move_piece(1, 0)
            elif action == 'soft_drop':
                if self.move_piece(0, 1):
                    # Reset fall timer for soft drop
                    self.last_fall_time = pygame.time.get_ticks()
            elif action == 'rotate_cw':
                self.rotate_piece(clockwise=True)
            elif action == 'rotate_ccw':
                self.rotate_piece(clockwise=False)
            elif action == 'hard_drop':
                self.hard_drop()
