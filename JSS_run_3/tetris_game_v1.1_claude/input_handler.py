"""
InputHandler for processing keyboard and mouse input.
"""

import pygame


class InputHandler:
    """Handles keyboard input and maps to game actions."""
    
    def __init__(self):
        """Initialize input handler."""
        self.key_pressed = {}
        self.last_move_time = 0
        self.last_rotate_time = 0
    
    def handle_event(self, event, game_state):
        """
        Process a pygame event.
        
        Args:
            event: Pygame event
            game_state: Current game state
            
        Returns:
            String action or None
        """
        if event.type == pygame.KEYDOWN:
            # Pause with ESC or P
            if event.key == pygame.K_ESCAPE or event.key == pygame.K_p:
                if game_state.is_playing() or game_state.is_paused():
                    return 'pause'
            
            # Movement keys (only when playing)
            if game_state.is_playing():
                if event.key == pygame.K_LEFT:
                    return 'move_left'
                elif event.key == pygame.K_RIGHT:
                    return 'move_right'
                elif event.key == pygame.K_DOWN:
                    return 'soft_drop'
                elif event.key == pygame.K_UP:
                    return 'rotate_cw'
                elif event.key == pygame.K_SPACE:
                    return 'hard_drop'
                elif event.key == pygame.K_z:
                    return 'rotate_ccw'
        
        return None
    
    def get_continuous_actions(self, game_state, current_time):
        """
        Get actions from held keys (for continuous movement).
        
        Args:
            game_state: Current game state
            current_time: Current time in milliseconds
            
        Returns:
            String action or None
        """
        if not game_state.is_playing():
            return None
        
        keys = pygame.key.get_pressed()
        
        # Continuous left movement
        if keys[pygame.K_LEFT]:
            if current_time - self.last_move_time > 100:  # 100ms delay
                self.last_move_time = current_time
                return 'move_left'
        
        # Continuous right movement
        if keys[pygame.K_RIGHT]:
            if current_time - self.last_move_time > 100:
                self.last_move_time = current_time
                return 'move_right'
        
        # Continuous soft drop
        if keys[pygame.K_DOWN]:
            if current_time - self.last_move_time > 50:  # Faster for down
                self.last_move_time = current_time
                return 'soft_drop'
        
        return None
