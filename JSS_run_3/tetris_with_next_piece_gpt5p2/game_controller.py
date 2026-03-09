
import pygame
from constants import *
from grid import Grid
from tetromino import Tetromino
from score_manager import ScoreManager
from ui import UI

class GameController:

    def __init__(self,screen):

        self.screen = screen
        self.grid = Grid()
        self.score_manager = ScoreManager()
        self.ui = UI(screen)

        self.current_piece = Tetromino()
        self.next_piece = Tetromino()

        self.state = "PLAYING"

        self.last_fall = pygame.time.get_ticks()
        self.fall_speed = BASE_FALL_SPEED

    def spawn_piece(self):
        self.current_piece = self.next_piece
        self.next_piece = Tetromino()

    def update_speed(self):
        for threshold,speed in SPEED_THRESHOLDS.items():
            if self.score_manager.score >= threshold:
                self.fall_speed = speed

    def handle_input(self):

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] and self.grid.valid_position(self.current_piece,dx=-1):
            self.current_piece.x -= 1

        if keys[pygame.K_RIGHT] and self.grid.valid_position(self.current_piece,dx=1):
            self.current_piece.x += 1

        if keys[pygame.K_DOWN] and self.grid.valid_position(self.current_piece,dy=1):
            self.current_piece.y += 1

    def rotate(self):
        old = self.current_piece.shape
        self.current_piece.rotate()

        if not self.grid.valid_position(self.current_piece):
            self.current_piece.shape = old

    def update(self):

        now = pygame.time.get_ticks()

        if now - self.last_fall > self.fall_speed:

            if self.grid.valid_position(self.current_piece,dy=1):
                self.current_piece.y += 1

            else:

                self.grid.lock_piece(self.current_piece)

                cleared = self.grid.clear_rows()

                if cleared:
                    self.score_manager.add_score(cleared)

                self.update_speed()

                self.spawn_piece()

                if not self.grid.valid_position(self.current_piece):
                    self.state = "GAME_OVER"
                    self.score_manager.save_high_score()

            self.last_fall = now

    def draw(self):

        self.screen.fill(BLACK)

        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):

                rect = pygame.Rect(
                    GRID_OFFSET_X + x*CELL_SIZE,
                    GRID_OFFSET_Y + y*CELL_SIZE,
                    CELL_SIZE,
                    CELL_SIZE
                )

                pygame.draw.rect(self.screen,GRAY,rect,1)

                if self.grid.grid[y][x]:
                    pygame.draw.rect(self.screen,self.grid.grid[y][x],rect)

        for y,row in enumerate(self.current_piece.shape):
            for x,cell in enumerate(row):

                if cell:

                    rect = pygame.Rect(
                        GRID_OFFSET_X + (self.current_piece.x+x)*CELL_SIZE,
                        GRID_OFFSET_Y + (self.current_piece.y+y)*CELL_SIZE,
                        CELL_SIZE,
                        CELL_SIZE
                    )

                    pygame.draw.rect(self.screen,self.current_piece.color,rect)

        self.ui.draw_panel(self.score_manager.score,self.state,self.next_piece)
