
import pygame
from constants import *
from game_controller import GameController

def main():

    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    pygame.display.set_caption("Tetris")

    game = GameController(screen)

    running = True

    while running:

        pygame.time.delay(30)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    game.rotate()

        game.handle_input()

        if game.state == "PLAYING":
            game.update()

        game.draw()

        pygame.display.update()

    pygame.quit()

if __name__ == "__main__":
    main()
