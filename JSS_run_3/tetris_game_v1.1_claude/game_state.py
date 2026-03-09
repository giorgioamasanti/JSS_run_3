"""
GameState class managing overall game state and progression.
"""

from constants import (
    INITIAL_FALL_SPEED, MIN_FALL_SPEED, LINES_PER_LEVEL,
    SPEED_INCREASE_PER_LEVEL, SCORE_SINGLE, SCORE_DOUBLE,
    SCORE_TRIPLE, SCORE_TETRIS
)


class GameState:
    """Manages game state including score, level, and status."""
    
    def __init__(self):
        """Initialize game state."""
        self.score = 0
        self.lines_cleared = 0
        self.level = 1
        self.status = 'ready'  # 'ready', 'playing', 'paused', 'game_over'
        self.fall_speed = INITIAL_FALL_SPEED
    
    def start_game(self):
        """Start or restart the game."""
        self.status = 'playing'
    
    def pause_game(self):
        """Pause the game."""
        if self.status == 'playing':
            self.status = 'paused'
    
    def resume_game(self):
        """Resume from pause."""
        if self.status == 'paused':
            self.status = 'playing'
    
    def toggle_pause(self):
        """Toggle between playing and paused."""
        if self.status == 'playing':
            self.pause_game()
        elif self.status == 'paused':
            self.resume_game()
    
    def end_game(self):
        """Set game over state."""
        self.status = 'game_over'
    
    def reset(self):
        """Reset game state for a new game."""
        self.score = 0
        self.lines_cleared = 0
        self.level = 1
        self.status = 'ready'
        self.fall_speed = INITIAL_FALL_SPEED
    
    def add_lines(self, num_lines):
        """
        Add cleared lines and update score/level.
        
        Args:
            num_lines: Number of lines cleared (1-4)
        """
        if num_lines == 0:
            return
        
        # Update score based on number of lines
        score_values = {
            1: SCORE_SINGLE,
            2: SCORE_DOUBLE,
            3: SCORE_TRIPLE,
            4: SCORE_TETRIS
        }
        self.score += score_values.get(num_lines, 0) * self.level
        
        # Update lines cleared
        old_level = self.level
        self.lines_cleared += num_lines
        
        # Calculate new level
        self.level = 1 + (self.lines_cleared // LINES_PER_LEVEL)
        
        # Update fall speed if level changed
        if self.level != old_level:
            self.update_fall_speed()
    
    def update_fall_speed(self):
        """Update fall speed based on current level."""
        speed_reduction = (self.level - 1) * SPEED_INCREASE_PER_LEVEL
        self.fall_speed = max(MIN_FALL_SPEED, INITIAL_FALL_SPEED - speed_reduction)
    
    def get_fall_speed(self):
        """
        Get current fall speed in milliseconds.
        
        Returns:
            Fall speed in ms
        """
        return self.fall_speed
    
    def is_playing(self):
        """Check if game is actively playing."""
        return self.status == 'playing'
    
    def is_paused(self):
        """Check if game is paused."""
        return self.status == 'paused'
    
    def is_game_over(self):
        """Check if game is over."""
        return self.status == 'game_over'
    
    def is_ready(self):
        """Check if game is ready to start."""
        return self.status == 'ready'
