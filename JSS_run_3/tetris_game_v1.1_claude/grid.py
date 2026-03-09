"""
Grid class managing the Tetris game board.
"""

from constants import GRID_WIDTH, GRID_HEIGHT


class Grid:
    """Manages the Tetris grid, including piece placement and row clearing."""
    
    def __init__(self):
        """Initialize an empty grid."""
        self.width = GRID_WIDTH
        self.height = GRID_HEIGHT
        # Grid stores color for each occupied cell, None for empty
        self.grid = [[None for _ in range(self.width)] for _ in range(self.height)]
    
    def is_valid_position(self, cells):
        """
        Check if a set of cells represents a valid position.
        
        Args:
            cells: List of (x, y) tuples
            
        Returns:
            Boolean indicating if all cells are valid
        """
        for x, y in cells:
            # Check boundaries
            if x < 0 or x >= self.width or y >= self.height:
                return False
            # Allow pieces above grid (y < 0) during spawn
            if y >= 0:
                # Check collision with placed pieces
                if self.grid[y][x] is not None:
                    return False
        return True
    
    def place_piece(self, tetromino):
        """
        Place a tetromino on the grid permanently.
        
        Args:
            tetromino: Tetromino instance to place
        """
        cells = tetromino.get_cells()
        for x, y in cells:
            if 0 <= y < self.height and 0 <= x < self.width:
                self.grid[y][x] = tetromino.color
    
    def clear_full_rows(self):
        """
        Clear all full rows and shift remaining rows down.
        
        Returns:
            Number of rows cleared
        """
        rows_cleared = 0
        y = self.height - 1
        
        while y >= 0:
            if all(cell is not None for cell in self.grid[y]):
                # Row is full, remove it
                del self.grid[y]
                # Add empty row at top
                self.grid.insert(0, [None for _ in range(self.width)])
                rows_cleared += 1
                # Don't decrement y, check same index again
            else:
                y -= 1
        
        return rows_cleared
    
    def is_game_over(self, tetromino):
        """
        Check if a newly spawned piece collides immediately.
        
        Args:
            tetromino: Newly spawned tetromino
            
        Returns:
            Boolean indicating game over condition
        """
        cells = tetromino.get_cells()
        for x, y in cells:
            if y >= 0 and 0 <= x < self.width:
                if self.grid[y][x] is not None:
                    return True
        return False
    
    def get_cell_color(self, x, y):
        """
        Get the color of a cell at given position.
        
        Args:
            x: Column index
            y: Row index
            
        Returns:
            Color tuple or None if empty
        """
        if 0 <= y < self.height and 0 <= x < self.width:
            return self.grid[y][x]
        return None
    
    def reset(self):
        """Clear the grid completely."""
        self.grid = [[None for _ in range(self.width)] for _ in range(self.height)]
