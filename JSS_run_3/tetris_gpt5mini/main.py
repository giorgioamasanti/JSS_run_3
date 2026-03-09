import pygame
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
