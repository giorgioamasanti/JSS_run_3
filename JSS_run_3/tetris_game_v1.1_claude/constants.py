"""
Constants for Tetris game.
Contains all configuration values, colors, and tetromino shapes.
"""

# Window settings
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 700
FPS = 60

# Grid settings
GRID_WIDTH = 10
GRID_HEIGHT = 20
CELL_SIZE = 30

# Calculate grid position to center it
GRID_X = 50
GRID_Y = 50

# UI Panel settings
PANEL_X = GRID_X + GRID_WIDTH * CELL_SIZE + 30
PANEL_WIDTH = WINDOW_WIDTH - PANEL_X - 20

# Colors (RGB)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)
DARK_GRAY = (50, 50, 50)
BACKGROUND = (20, 20, 30)
GRID_COLOR = (40, 40, 50)

# Tetromino colors
CYAN = (0, 255, 255)      # I piece
YELLOW = (255, 255, 0)    # O piece
PURPLE = (128, 0, 128)    # T piece
GREEN = (0, 255, 0)       # S piece
RED = (255, 0, 0)         # Z piece
BLUE = (0, 0, 255)        # J piece
ORANGE = (255, 165, 0)    # L piece

# Tetromino shapes (using standard Tetris rotations)
SHAPES = {
    'I': [
        [(0, 1), (1, 1), (2, 1), (3, 1)],
        [(2, 0), (2, 1), (2, 2), (2, 3)],
        [(0, 2), (1, 2), (2, 2), (3, 2)],
        [(1, 0), (1, 1), (1, 2), (1, 3)]
    ],
    'O': [
        [(1, 0), (2, 0), (1, 1), (2, 1)],
        [(1, 0), (2, 0), (1, 1), (2, 1)],
        [(1, 0), (2, 0), (1, 1), (2, 1)],
        [(1, 0), (2, 0), (1, 1), (2, 1)]
    ],
    'T': [
        [(1, 0), (0, 1), (1, 1), (2, 1)],
        [(1, 0), (1, 1), (2, 1), (1, 2)],
        [(0, 1), (1, 1), (2, 1), (1, 2)],
        [(1, 0), (0, 1), (1, 1), (1, 2)]
    ],
    'S': [
        [(1, 0), (2, 0), (0, 1), (1, 1)],
        [(1, 0), (1, 1), (2, 1), (2, 2)],
        [(1, 1), (2, 1), (0, 2), (1, 2)],
        [(0, 0), (0, 1), (1, 1), (1, 2)]
    ],
    'Z': [
        [(0, 0), (1, 0), (1, 1), (2, 1)],
        [(2, 0), (1, 1), (2, 1), (1, 2)],
        [(0, 1), (1, 1), (1, 2), (2, 2)],
        [(1, 0), (0, 1), (1, 1), (0, 2)]
    ],
    'J': [
        [(0, 0), (0, 1), (1, 1), (2, 1)],
        [(1, 0), (2, 0), (1, 1), (1, 2)],
        [(0, 1), (1, 1), (2, 1), (2, 2)],
        [(1, 0), (1, 1), (0, 2), (1, 2)]
    ],
    'L': [
        [(2, 0), (0, 1), (1, 1), (2, 1)],
        [(1, 0), (1, 1), (1, 2), (2, 2)],
        [(0, 1), (1, 1), (2, 1), (0, 2)],
        [(0, 0), (1, 0), (1, 1), (1, 2)]
    ]
}

SHAPE_COLORS = {
    'I': CYAN,
    'O': YELLOW,
    'T': PURPLE,
    'S': GREEN,
    'Z': RED,
    'J': BLUE,
    'L': ORANGE
}

# Game timing (milliseconds)
INITIAL_FALL_SPEED = 1000  # 1 second
MIN_FALL_SPEED = 100        # Fastest speed

# Scoring
SCORE_SINGLE = 100
SCORE_DOUBLE = 300
SCORE_TRIPLE = 500
SCORE_TETRIS = 800

# Level progression
LINES_PER_LEVEL = 10
SPEED_INCREASE_PER_LEVEL = 50  # Decrease in fall time (ms)

# Input delays (milliseconds)
MOVE_DELAY = 100
ROTATE_DELAY = 150
SOFT_DROP_SPEED = 50

# File paths
HIGH_SCORE_FILE = 'high_scores.json'
AUDIO_FOLDER = 'audio'

# Audio settings
DEFAULT_VOLUME = 0.5
MUSIC_VOLUME = 0.3
SFX_VOLUME = 0.5
