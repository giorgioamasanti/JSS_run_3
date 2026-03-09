class Grid:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.grid = [[None for _ in range(cols)] for _ in range(rows)]

    def place_piece(self, piece):
        for x, y in piece.get_coords():
            self.grid[y][x] = piece.color

    def clear_full_rows(self):
        full_rows = [i for i,row in enumerate(self.grid) if None not in row]
        for row in full_rows:
            del self.grid[row]
            self.grid.insert(0, [None for _ in range(self.cols)])
        return len(full_rows)

    def check_collision(self, piece):
        for x, y in piece.get_coords():
            if y >= self.rows or x < 0 or x >= self.cols or (y >=0 and self.grid[y][x]):
                return True
        return False
