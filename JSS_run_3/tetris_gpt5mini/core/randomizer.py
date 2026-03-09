import random
from core.tetromino import Tetromino

class Randomizer:
    def __init__(self):
        self.history = []

    def next_piece(self):
        shapes = list('IOTSZJL')
        while True:
            choice = random.choice(shapes)
            if self.history[-2:].count(choice) < 2:
                self.history.append(choice)
                return Tetromino(choice)
