import random
from settings import *

class Tetromino:
    def __init__(self, shape_key):
        self.shape_key = shape_key
        self.matrix = [row[:] for row in SHAPES[shape_key]] # Deep copy
        self.color = SHAPE_COLORS[shape_key]
        self.x = COLS // 2 - len(self.matrix[0]) // 2
        self.y = 0

    def rotate(self):
        # Transpose and reverse rows for 90 degree clockwise rotation
        self.matrix = [list(row) for row in zip(*self.matrix[::-1])]

    def get_positions(self):
        # Returns global grid coordinates of the active blocks in this piece
        positions = []
        for r, row in enumerate(self.matrix):
            for c, val in enumerate(row):
                if val:
                    positions.append((self.x + c, self.y + r))
        return positions
