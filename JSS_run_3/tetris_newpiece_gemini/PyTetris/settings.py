import pygame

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
