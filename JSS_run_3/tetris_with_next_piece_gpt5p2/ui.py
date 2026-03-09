
import pygame
from constants import *

class UI:

    def __init__(self,screen):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial",20)

    def draw_panel(self,score,state,next_piece):
        pygame.draw.rect(self.screen,GRAY,(350,50,150,400))

        self.draw_text("Score: "+str(score),360,70)
        self.draw_text("State: "+state,360,100)

        self.draw_text("Next:",360,130)

        if next_piece:
            for y,row in enumerate(next_piece.shape):
                for x,cell in enumerate(row):
                    if cell:
                        rect = pygame.Rect(
                            PREVIEW_X + x*CELL_SIZE,
                            PREVIEW_Y + y*CELL_SIZE,
                            CELL_SIZE,
                            CELL_SIZE
                        )
                        pygame.draw.rect(self.screen,next_piece.color,rect)
                        pygame.draw.rect(self.screen,WHITE,rect,1)

    def draw_text(self,text,x,y):
        surface = self.font.render(text,True,WHITE)
        self.screen.blit(surface,(x,y))
