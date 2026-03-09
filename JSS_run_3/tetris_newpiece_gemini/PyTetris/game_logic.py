import random
import json
import os
from settings import *
from tetromino import Tetromino

class GameLogic:
    def __init__(self):
        self.grid = [[(0, 0, 0) for _ in range(COLS)] for _ in range(ROWS)]
        self.current_piece = None
        self.next_piece = None
        self.score = 0
        self.lines_cleared = 0
        self.level = 1
        self.game_over = False
        self.fall_speed = INITIAL_FALL_SPEED
        self.last_two_pieces = [] # For randomizer logic
        
        # Load high scores
        self.high_score = self.load_high_score()
        
        self.spawn_piece()

    def get_random_shape(self):
        # REQUIREMENT: The same piece is not generated 3 times consecutively
        keys = list(SHAPES.keys())
        while True:
            choice = random.choice(keys)
            if len(self.last_two_pieces) == 2:
                if self.last_two_pieces[0] == choice and self.last_two_pieces[1] == choice:
                    continue # Try again
            
            # Update history
            self.last_two_pieces.append(choice)
            if len(self.last_two_pieces) > 2:
                self.last_two_pieces.pop(0)
            return choice

    def spawn_piece(self):
        if self.next_piece:
            self.current_piece = self.next_piece
        else:
            self.current_piece = Tetromino(self.get_random_shape())
        
        self.next_piece = Tetromino(self.get_random_shape())
        
        # Check immediate collision (Game Over condition)
        if not self.valid_move(self.current_piece):
            self.game_over = True

    def valid_move(self, piece, dx=0, dy=0):
        for r, row in enumerate(piece.matrix):
            for c, val in enumerate(row):
                if val:
                    new_x = piece.x + c + dx
                    new_y = piece.y + r + dy
                    
                    if new_x < 0 or new_x >= COLS or new_y >= ROWS:
                        return False
                    if new_y >= 0 and self.grid[new_y][new_x] != (0, 0, 0):
                        return False
        return True

    def lock_piece(self):
        for r, row in enumerate(self.current_piece.matrix):
            for c, val in enumerate(row):
                if val:
                    self.grid[self.current_piece.y + r][self.current_piece.x + c] = self.current_piece.color
        
        rows_cleared = self.clear_rows()
        self.update_score(rows_cleared)
        self.spawn_piece()
        return rows_cleared > 0 # Return True if sound should play

    def clear_rows(self):
        cleared = 0
        # Rebuild grid approach for safety
        new_grid = [row for row in self.grid if (0,0,0) in row]
        cleared_count = ROWS - len(new_grid)
        for _ in range(cleared_count):
            new_grid.insert(0, [(0, 0, 0) for _ in range(COLS)])
        self.grid = new_grid
        return cleared_count

    def update_score(self, lines):
        if lines == 0: return
        
        points = {1: 100, 2: 300, 3: 500, 4: 800}
        self.score += points.get(lines, 0)
        self.lines_cleared += lines
        
        # Level up / Speed up logic
        if self.score > self.level * 500:
            self.level += 1
            self.fall_speed = max(100, INITIAL_FALL_SPEED - (self.level * SPEED_INCREMENT))

        if self.score > self.high_score:
            self.high_score = self.score
            self.save_high_score()

    def load_high_score(self):
        if not os.path.exists("scores.json"):
            return 0
        try:
            with open("scores.json", "r") as f:
                data = json.load(f)
                return data.get("highscore", 0)
        except:
            return 0

    def save_high_score(self):
        with open("scores.json", "w") as f:
            json.dump({"highscore": self.high_score}, f)
