import zipfile
import os

# Directory structure and file content
tetris_files = {
    'main.py': """import pygame
from core.grid import Grid
from core.tetromino import Tetromino
from core.game_state import GameState
from core.randomizer import Randomizer
from ui.display import Display
from ui.control_panel import ControlPanel
from audio.sound_manager import SoundManager

pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 500, 800
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Tetris')

clock = pygame.time.Clock()

grid = Grid(20, 10)
game_state = GameState()
randomizer = Randomizer()
display = Display(screen, grid, game_state)
control_panel = ControlPanel(screen, game_state)
sound_manager = SoundManager()

current_piece = randomizer.next_piece()
next_piece = randomizer.next_piece()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                current_piece.move_left(grid)
            elif event.key == pygame.K_RIGHT:
                current_piece.move_right(grid)
            elif event.key == pygame.K_DOWN:
                current_piece.move_down(grid)
            elif event.key == pygame.K_UP:
                current_piece.rotate(grid)

    if not current_piece.move_down(grid):
        grid.place_piece(current_piece)
        rows_cleared = grid.clear_full_rows()
        game_state.update_score(rows_cleared)
        current_piece = next_piece
        next_piece = randomizer.next_piece()
        if grid.check_collision(current_piece):
            print('Game Over')
            running = False

    display.render(current_piece, next_piece)
    control_panel.render()
    pygame.display.flip()
    clock.tick(game_state.fall_speed)

pygame.quit()
""",
    'config.py': """CELL_SIZE = 40
GRID_WIDTH = 10
GRID_HEIGHT = 20
FALL_SPEED_INITIAL = 30
""",
    'constants.py': """SHAPES = {
    'I': [[1,1,1,1]],
    'O': [[1,1],[1,1]],
    'T': [[0,1,0],[1,1,1]],
    'S': [[0,1,1],[1,1,0]],
    'Z': [[1,1,0],[0,1,1]],
    'J': [[1,0,0],[1,1,1]],
    'L': [[0,0,1],[1,1,1]]
}
COLORS = {
    'I': (0,255,255),
    'O': (255,255,0),
    'T': (128,0,128),
    'S': (0,255,0),
    'Z': (255,0,0),
    'J': (0,0,255),
    'L': (255,165,0)
}
""",
    'core/grid.py': """class Grid:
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
""",
    'core/tetromino.py': """from constants import SHAPES, COLORS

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
""",
    'core/game_state.py': """class GameState:
    def __init__(self):
        self.score = 0
        self.fall_speed = 30

    def update_score(self, rows_cleared):
        self.score += rows_cleared * 100
        if self.score >= 500:
            self.fall_speed = 20
        if self.score >= 1000:
            self.fall_speed = 10
""",
    'core/randomizer.py': """import random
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
""",
    'ui/display.py': """import pygame
from config import CELL_SIZE

class Display:
    def __init__(self, screen, grid, game_state):
        self.screen = screen
        self.grid = grid
        self.game_state = game_state

    def render(self, current_piece, next_piece):
        self.screen.fill((0,0,0))
        # Draw grid blocks
        for y,row in enumerate(self.grid.grid):
            for x,cell in enumerate(row):
                if cell:
                    pygame.draw.rect(self.screen, cell, (x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE))
        # Draw current piece
        for x,y in current_piece.get_coords():
            if y>=0:
                pygame.draw.rect(self.screen, current_piece.color, (x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE))
        # Draw next piece preview
        preview_x = CELL_SIZE * (self.grid.cols + 1)
        preview_y = CELL_SIZE
        font = pygame.font.SysFont('Arial', 20)
        text = font.render('Next:', True, (255,255,255))
        self.screen.blit(text, (preview_x, 0))
        for i,row in enumerate(next_piece.shape):
            for j,val in enumerate(row):
                if val:
                    pygame.draw.rect(self.screen, next_piece.color, 
                                     (preview_x + j*CELL_SIZE, preview_y + i*CELL_SIZE, CELL_SIZE, CELL_SIZE))
""",
    'ui/control_panel.py': """import pygame

class ControlPanel:
    def __init__(self, screen, game_state):
        self.screen = screen
        self.game_state = game_state

    def render(self):
        font = pygame.font.SysFont('Arial', 24)
        score_text = font.render(f'Score: {self.game_state.score}', True, (255,255,255))
        self.screen.blit(score_text, (10,10))
""",
    'audio/sound_manager.py': """import pygame
class SoundManager:
    def __init__(self):
        pygame.mixer.init()
        self.sounds = {
            'bg_music': 'assets/sounds/bg_music.mp3',
            'place': 'assets/sounds/place.wav',
            'row_clear': 'assets/sounds/row_clear.wav',
            'game_over': 'assets/sounds/game_over.wav'
        }
    def play_sound(self, sound_name):
        try:
            sound_file = self.sounds.get(sound_name)
            if sound_file.endswith('.mp3'):
                pygame.mixer.music.load(sound_file)
                pygame.mixer.music.play(-1)
            else:
                sound = pygame.mixer.Sound(sound_file)
                sound.play()
        except Exception as e:
            print(f\"Sound '{sound_name}' could not play: {e}\")
""",
    # Audio placeholders as bytes
    'assets/sounds/bg_music.mp3': b'',
    'assets/sounds/place.wav': b'',
    'assets/sounds/row_clear.wav': b'',
    'assets/sounds/game_over.wav': b'',
}

zip_name = 'tetris_project_next_piece_final.zip'

with zipfile.ZipFile(zip_name, 'w') as zipf:
    for filepath, content in tetris_files.items():
        folder = os.path.dirname(filepath)
        if folder:
            os.makedirs(folder, exist_ok=True)

        if isinstance(content, bytes):
            with open(filepath, 'wb') as f:
                f.write(content)
        else:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)

        # Add to zip
        zipf.write(filepath, arcname=filepath)

print(f'{zip_name} created successfully.')