
import random
from constants import *

SHAPES = {
    "I": [[1,1,1,1]],
    "O": [[1,1],[1,1]],
    "T": [[0,1,0],[1,1,1]],
    "L": [[1,0,0],[1,1,1]],
    "J": [[0,0,1],[1,1,1]],
    "S": [[0,1,1],[1,1,0]],
    "Z": [[1,1,0],[0,1,1]]
}

COLORS = {
    "I": CYAN,
    "O": YELLOW,
    "T": PURPLE,
    "L": ORANGE,
    "J": BLUE,
    "S": GREEN,
    "Z": RED
}

class Tetromino:
    last_two = []

    def __init__(self, shape_key=None):
        if shape_key is None:
            shape_key = self.random_shape()

        self.shape_key = shape_key
        self.shape = [row[:] for row in SHAPES[self.shape_key]]
        self.color = COLORS[self.shape_key]

        self.x = GRID_WIDTH // 2 - len(self.shape[0]) // 2
        self.y = 0

    def random_shape(self):
        keys = list(SHAPES.keys())

        while True:
            choice = random.choice(keys)
            if len(Tetromino.last_two) < 2 or not (
                Tetromino.last_two[-1] == choice and
                Tetromino.last_two[-2] == choice):

                Tetromino.last_two.append(choice)

                if len(Tetromino.last_two) > 2:
                    Tetromino.last_two.pop(0)

                return choice

    def rotate(self):
        self.shape = [list(row) for row in zip(*self.shape[::-1])]
