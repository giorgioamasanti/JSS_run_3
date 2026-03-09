"""
Randomizer for generating tetromino pieces.
Ensures no piece appears 3+ times consecutively.
"""

import random
from tetromino import Tetromino


class Randomizer:
    """Generates tetromino pieces with constraints."""
    
    def __init__(self):
        """Initialize the randomizer."""
        self.shapes = ['I', 'O', 'T', 'S', 'Z', 'J', 'L']
        self.history = []
    
    def get_next_piece(self):
        """
        Generate the next tetromino piece.
        Ensures the same piece doesn't appear 3 times in a row.
        
        Returns:
            New Tetromino instance
        """
        # If last two pieces are the same, exclude that shape
        if len(self.history) >= 2 and self.history[-1] == self.history[-2]:
            available_shapes = [s for s in self.shapes if s != self.history[-1]]
            shape = random.choice(available_shapes)
        else:
            shape = random.choice(self.shapes)
        
        self.history.append(shape)
        
        # Keep history limited to last 3 pieces
        if len(self.history) > 3:
            self.history.pop(0)
        
        return Tetromino(shape)
    
    def reset(self):
        """Reset the randomizer history."""
        self.history = []
