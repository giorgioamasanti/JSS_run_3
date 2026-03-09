import pygame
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
