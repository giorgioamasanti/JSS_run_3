import pygame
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
