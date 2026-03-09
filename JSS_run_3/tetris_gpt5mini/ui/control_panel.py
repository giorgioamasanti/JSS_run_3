import pygame

class ControlPanel:
    def __init__(self, screen, game_state):
        self.screen = screen
        self.game_state = game_state

    def render(self):
        font = pygame.font.SysFont('Arial', 24)
        score_text = font.render(f'Score: {self.game_state.score}', True, (255,255,255))
        self.screen.blit(score_text, (10,10))
