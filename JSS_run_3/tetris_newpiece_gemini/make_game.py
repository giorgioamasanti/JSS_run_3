import os

# Define the folder name
folder_name = "PyTetris"

# Define the file contents
files = {
    "settings.py": r'''import pygame

# Screen Dimensions
SCREEN_WIDTH = 500  # 300 for grid + 200 for control panel
SCREEN_HEIGHT = 600
GRID_WIDTH = 300
GRID_HEIGHT = 600
BLOCK_SIZE = 30
COLS = 10
ROWS = 20
PANEL_WIDTH = 200

# Colors (R, G, B)
BLACK = (20, 20, 20)
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
LIGHT_GRAY = (100, 100, 100)
RED = (220, 20, 60)
CYAN = (0, 255, 255)
GREEN = (50, 205, 50)
BLUE = (65, 105, 225)
ORANGE = (255, 165, 0)
YELLOW = (255, 215, 0)
PURPLE = (128, 0, 128)
BORDER_COLOR = (255, 255, 255)

# Game Physics
INITIAL_FALL_SPEED = 500 # Milliseconds
SPEED_INCREMENT = 50     # How much to speed up by

# Tetromino Shapes
SHAPES = {
    'I': [[1, 1, 1, 1]],
    'O': [[1, 1], 
          [1, 1]],
    'T': [[0, 1, 0], 
          [1, 1, 1]],
    'S': [[0, 1, 1], 
          [1, 1, 0]],
    'Z': [[1, 1, 0], 
          [0, 1, 1]],
    'J': [[1, 0, 0], 
          [1, 1, 1]],
    'L': [[0, 0, 1], 
          [1, 1, 1]]
}

SHAPE_COLORS = {
    'I': CYAN, 'O': YELLOW, 'T': PURPLE, 'S': GREEN, 
    'Z': RED, 'J': BLUE, 'L': ORANGE
}
''',

    "tetromino.py": r'''import random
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
''',

    "ui_elements.py": r'''import pygame
from settings import *

class Button:
    def __init__(self, x, y, width, height, text, font, action_code):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = font
        self.action_code = action_code
        self.hovered = False

    def draw(self, surface):
        color = LIGHT_GRAY if self.hovered else GRAY
        pygame.draw.rect(surface, color, self.rect)
        pygame.draw.rect(surface, WHITE, self.rect, 2) # Border
        
        text_surf = self.font.render(self.text, True, WHITE)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

    def check_hover(self, mouse_pos):
        self.hovered = self.rect.collidepoint(mouse_pos)

    def is_clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)

class ControlPanel:
    def __init__(self, surface, font):
        self.surface = surface
        self.font = font
        self.buttons = []
        self.setup_buttons()

    def setup_buttons(self):
        btn_w, btn_h = 160, 40
        start_x = GRID_WIDTH + (PANEL_WIDTH - btn_w) // 2
        
        # Adjusted Y positions to make room for Next Piece box
        self.buttons.append(Button(start_x, 320, btn_w, btn_h, "Start / Resume", self.font, 'START'))
        self.buttons.append(Button(start_x, 370, btn_w, btn_h, "Pause", self.font, 'PAUSE'))
        self.buttons.append(Button(start_x, 420, btn_w, btn_h, "Settings", self.font, 'SETTINGS'))
        self.buttons.append(Button(start_x, 470, btn_w, btn_h, "High Scores", self.font, 'HIGHSCORE'))

    def draw_next_piece(self, piece):
        # Preview Box Dimensions
        box_x = GRID_WIDTH + 40
        box_y = 190
        box_size = 120
        
        # Draw Box Label
        label = self.font.render("NEXT:", True, WHITE)
        self.surface.blit(label, (box_x, box_y - 25))
        
        # Draw Background Box
        pygame.draw.rect(self.surface, GRAY, (box_x, box_y, box_size, box_size))
        pygame.draw.rect(self.surface, WHITE, (box_x, box_y, box_size, box_size), 2)

        if piece:
            # Calculate centering offsets
            p_width = len(piece.matrix[0]) * BLOCK_SIZE
            p_height = len(piece.matrix) * BLOCK_SIZE
            off_x = box_x + (box_size - p_width) // 2
            off_y = box_y + (box_size - p_height) // 2

            for r, row in enumerate(piece.matrix):
                for c, val in enumerate(row):
                    if val:
                        rect = pygame.Rect(off_x + c * BLOCK_SIZE, off_y + r * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
                        pygame.draw.rect(self.surface, piece.color, rect)
                        pygame.draw.rect(self.surface, WHITE, rect, 1)

    def draw(self, score, level, state_text, next_piece=None):
        # Draw Background
        pygame.draw.rect(self.surface, BLACK, (GRID_WIDTH, 0, PANEL_WIDTH, SCREEN_HEIGHT))
        pygame.draw.line(self.surface, BORDER_COLOR, (GRID_WIDTH, 0), (GRID_WIDTH, SCREEN_HEIGHT), 2)

        # Draw Labels
        title = self.font.render("PYTETRIS", True, WHITE)
        self.surface.blit(title, (GRID_WIDTH + 50, 20))

        score_lbl = self.font.render(f"Score: {score}", True, WHITE)
        self.surface.blit(score_lbl, (GRID_WIDTH + 20, 70))

        level_lbl = self.font.render(f"Level: {level}", True, WHITE)
        self.surface.blit(level_lbl, (GRID_WIDTH + 20, 100))

        state_lbl = self.font.render(state_text, True, GREEN if state_text == "PLAYING" else RED)
        self.surface.blit(state_lbl, (GRID_WIDTH + 20, 135))

        # Draw Next Piece Preview
        self.draw_next_piece(next_piece)

        # Draw Buttons
        for btn in self.buttons:
            btn.draw(self.surface)
''',

    "game_logic.py": r'''import random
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
''',

    "main.py": r'''import pygame
import sys
from settings import *
from game_logic import GameLogic
from ui_elements import ControlPanel

# Initialize Pygame
pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("PyTetris Modular")
clock = pygame.time.Clock()
font = pygame.font.SysFont('Arial', 20)

# Load Dummy Sounds
def play_sound(name):
    # try: pygame.mixer.Sound(f"{name}.wav").play()
    # except: pass
    pass

def draw_grid(surface, grid):
    # Draw field background
    pygame.draw.rect(surface, BLACK, (0, 0, GRID_WIDTH, GRID_HEIGHT))
    
    # Draw locked blocks
    for y, row in enumerate(grid):
        for x, color in enumerate(row):
            if color != (0, 0, 0):
                rect = pygame.Rect(x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
                pygame.draw.rect(surface, color, rect)
                pygame.draw.rect(surface, GRAY, rect, 1) # Block border

    # Draw grid lines
    for i in range(ROWS + 1):
        pygame.draw.line(surface, (30, 30, 30), (0, i * BLOCK_SIZE), (GRID_WIDTH, i * BLOCK_SIZE))
    for j in range(COLS + 1):
        pygame.draw.line(surface, (30, 30, 30), (j * BLOCK_SIZE, 0), (j * BLOCK_SIZE, GRID_HEIGHT))

def draw_piece(surface, piece):
    if piece:
        for (x, y) in piece.get_positions():
            rect = pygame.Rect(x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
            pygame.draw.rect(surface, piece.color, rect)
            pygame.draw.rect(surface, WHITE, rect, 1)

def main():
    game = GameLogic()
    panel = ControlPanel(screen, font)
    
    fall_time = 0
    state = "PAUSED" # START, PLAYING, PAUSED, GAMEOVER, SETTINGS, HIGHSCORES
    
    # Settings vars
    music_on = True
    sfx_on = True

    running = True
    while running:
        dt = clock.tick(60) # 60 FPS
        fall_time += dt

        # --- EVENT HANDLING ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # Mouse Interactions (Control Panel)
            if event.type == pygame.MOUSEMOTION:
                for btn in panel.buttons:
                    btn.check_hover(event.pos)
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: # Left click
                    for btn in panel.buttons:
                        if btn.is_clicked(event.pos):
                            if btn.action_code == 'START':
                                if state == "GAMEOVER":
                                    game = GameLogic() # Reset
                                state = "PLAYING"
                            elif btn.action_code == 'PAUSE':
                                state = "PAUSED"
                            elif btn.action_code == 'SETTINGS':
                                state = "SETTINGS"
                            elif btn.action_code == 'HIGHSCORE':
                                state = "HIGHSCORES"

            # Keyboard Interactions
            if state == "PLAYING" and not game.game_over:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        if game.valid_move(game.current_piece, dx=-1):
                            game.current_piece.x -= 1
                    elif event.key == pygame.K_RIGHT:
                        if game.valid_move(game.current_piece, dx=1):
                            game.current_piece.x += 1
                    elif event.key == pygame.K_DOWN:
                        if game.valid_move(game.current_piece, dy=1):
                            game.current_piece.y += 1
                    elif event.key == pygame.K_UP:
                        old_matrix = game.current_piece.matrix
                        game.current_piece.rotate()
                        if not game.valid_move(game.current_piece):
                            game.current_piece.matrix = old_matrix

        # --- GAME UPDATE ---
        if state == "PLAYING" and not game.game_over:
            if fall_time >= game.fall_speed:
                if game.valid_move(game.current_piece, dy=1):
                    game.current_piece.y += 1
                else:
                    # Lock piece
                    did_clear = game.lock_piece()
                    if did_clear and sfx_on: play_sound('clear')
                    elif sfx_on: play_sound('lock')
                    
                    if game.game_over:
                        state = "GAMEOVER"
                        if sfx_on: play_sound('gameover')
                fall_time = 0

        # --- RENDERING ---
        screen.fill(BLACK)
        
        # Draw Game Area
        draw_grid(screen, game.grid)
        if state != "GAMEOVER":
            draw_piece(screen, game.current_piece)
        
        # Draw Side Panel (Passing game.next_piece for the preview)
        panel.draw(game.score, game.level, state, game.next_piece)

        # Draw Overlays based on State
        if state == "GAMEOVER":
            ov_surf = pygame.Surface((GRID_WIDTH, GRID_HEIGHT), pygame.SRCALPHA)
            ov_surf.fill((0, 0, 0, 150))
            screen.blit(ov_surf, (0,0))
            txt = font.render("GAME OVER", True, RED)
            screen.blit(txt, (GRID_WIDTH//2 - 50, GRID_HEIGHT//2))
        
        elif state == "SETTINGS":
            # Simple settings rendering
            pygame.draw.rect(screen, BLACK, (50, 200, 200, 150))
            pygame.draw.rect(screen, WHITE, (50, 200, 200, 150), 2)
            txt = font.render(f"Music: {'ON' if music_on else 'OFF'}", True, WHITE)
            screen.blit(txt, (70, 230))
            txt2 = font.render("Press Start to exit", True, GRAY)
            screen.blit(txt2, (70, 300))

        elif state == "HIGHSCORES":
             # Simple high score rendering
            pygame.draw.rect(screen, BLACK, (50, 200, 200, 150))
            pygame.draw.rect(screen, WHITE, (50, 200, 200, 150), 2)
            txt = font.render(f"High Score: {game.high_score}", True, YELLOW)
            screen.blit(txt, (70, 250))

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
'''
}

# Create the directory
if not os.path.exists(folder_name):
    os.makedirs(folder_name)

# Write the files
for filename, content in files.items():
    file_path = os.path.join(folder_name, filename)
    with open(file_path, "w", encoding='utf-8') as f:
        f.write(content)

print(f"Successfully updated '{folder_name}' with the Next Piece feature.")
print("You can now run 'python PyTetris/main.py' to play.")