from constants import SHAPES, COLORS

class Tetromino:
    def __init__(self, shape):
        self.shape = SHAPES[shape]
        self.color = COLORS[shape]
        self.x = 3
        self.y = -2

    def get_coords(self):
        coords = []
        for i, row in enumerate(self.shape):
            for j, val in enumerate(row):
                if val:
                    coords.append((self.x+j, self.y+i))
        return coords

    def move_left(self, grid):
        self.x -= 1
        if grid.check_collision(self):
            self.x += 1

    def move_right(self, grid):
        self.x += 1
        if grid.check_collision(self):
            self.x -= 1

    def move_down(self, grid):
        self.y += 1
        if grid.check_collision(self):
            self.y -= 1
            return False
        return True

    def rotate(self, grid):
        self.shape = [list(row) for row in zip(*self.shape[::-1])]
        if grid.check_collision(self):
            self.shape = [list(row) for row in zip(*self.shape)][::-1]
