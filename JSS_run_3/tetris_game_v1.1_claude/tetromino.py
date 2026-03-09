"""
Tetromino class representing individual game pieces.
"""

from constants import SHAPES, SHAPE_COLORS


class Tetromino:
    """Represents a Tetris piece with position, shape, and rotation."""
    
    def __init__(self, shape_type, x=3, y=0):
        """
        Initialize a tetromino.
        
        Args:
            shape_type: String key for shape ('I', 'O', 'T', 'S', 'Z', 'J', 'L')
            x: Starting x position (column)
            y: Starting y position (row)
        """
        self.shape_type = shape_type
        self.x = x
        self.y = y
        self.rotation = 0
        self.color = SHAPE_COLORS[shape_type]
        self.shapes = SHAPES[shape_type]
    
    def get_cells(self):
        """
        Get the grid positions of all cells occupied by this piece.
        
        Returns:
            List of (x, y) tuples representing absolute grid positions
        """
        cells = []
        shape = self.shapes[self.rotation]
        for dx, dy in shape:
            cells.append((self.x + dx, self.y + dy))
        return cells
    
    def rotate_cw(self):
        """Rotate the piece clockwise (increment rotation state)."""
        self.rotation = (self.rotation + 1) % len(self.shapes)
    
    def rotate_ccw(self):
        """Rotate the piece counter-clockwise (decrement rotation state)."""
        self.rotation = (self.rotation - 1) % len(self.shapes)
    
    def move(self, dx, dy):
        """
        Move the piece by a delta.
        
        Args:
            dx: Change in x position
            dy: Change in y position
        """
        self.x += dx
        self.y += dy
    
    def copy(self):
        """
        Create a copy of this tetromino.
        
        Returns:
            New Tetromino instance with same properties
        """
        new_piece = Tetromino(self.shape_type, self.x, self.y)
        new_piece.rotation = self.rotation
        return new_piece
