
from constants import *

class Grid:
    def __init__(self):
        self.grid = [[None for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]

    def valid_position(self, tetromino, dx=0, dy=0):
        for y,row in enumerate(tetromino.shape):
            for x,cell in enumerate(row):
                if cell:
                    new_x = tetromino.x + x + dx
                    new_y = tetromino.y + y + dy

                    if new_x < 0 or new_x >= GRID_WIDTH or new_y >= GRID_HEIGHT:
                        return False

                    if new_y >= 0 and self.grid[new_y][new_x]:
                        return False
        return True

    def lock_piece(self, tetromino):
        for y,row in enumerate(tetromino.shape):
            for x,cell in enumerate(row):
                if cell:
                    self.grid[tetromino.y+y][tetromino.x+x] = tetromino.color

    def clear_rows(self):
        new_grid = [row for row in self.grid if any(c is None for c in row)]
        cleared = GRID_HEIGHT - len(new_grid)

        while len(new_grid) < GRID_HEIGHT:
            new_grid.insert(0,[None]*GRID_WIDTH)

        self.grid = new_grid
        return cleared
