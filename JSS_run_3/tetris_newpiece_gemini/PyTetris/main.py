import pygame
import sys
from settings import *
from game_logic import GameLogic
from ui_elements import ControlPanel

# Initialize Pygame
pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("PyTetris Modular")
clock = pygame.time.Clock()
font = pygame.font.SysFont('Arial', 20)

# Load Dummy Sounds
def play_sound(name):
    # try: pygame.mixer.Sound(f"{name}.wav").play()
    # except: pass
    pass

def draw_grid(surface, grid):
    # Draw field background
    pygame.draw.rect(surface, BLACK, (0, 0, GRID_WIDTH, GRID_HEIGHT))
    
    # Draw locked blocks
    for y, row in enumerate(grid):
        for x, color in enumerate(row):
            if color != (0, 0, 0):
                rect = pygame.Rect(x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
                pygame.draw.rect(surface, color, rect)
                pygame.draw.rect(surface, GRAY, rect, 1) # Block border

    # Draw grid lines
    for i in range(ROWS + 1):
        pygame.draw.line(surface, (30, 30, 30), (0, i * BLOCK_SIZE), (GRID_WIDTH, i * BLOCK_SIZE))
    for j in range(COLS + 1):
        pygame.draw.line(surface, (30, 30, 30), (j * BLOCK_SIZE, 0), (j * BLOCK_SIZE, GRID_HEIGHT))

def draw_piece(surface, piece):
    if piece:
        for (x, y) in piece.get_positions():
            rect = pygame.Rect(x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
            pygame.draw.rect(surface, piece.color, rect)
            pygame.draw.rect(surface, WHITE, rect, 1)

def main():
    game = GameLogic()
    panel = ControlPanel(screen, font)
    
    fall_time = 0
    state = "PAUSED" # START, PLAYING, PAUSED, GAMEOVER, SETTINGS, HIGHSCORES
    
    # Settings vars
    music_on = True
    sfx_on = True

    running = True
    while running:
        dt = clock.tick(60) # 60 FPS
        fall_time += dt

        # --- EVENT HANDLING ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # Mouse Interactions (Control Panel)
            if event.type == pygame.MOUSEMOTION:
                for btn in panel.buttons:
                    btn.check_hover(event.pos)
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: # Left click
                    for btn in panel.buttons:
                        if btn.is_clicked(event.pos):
                            if btn.action_code == 'START':
                                if state == "GAMEOVER":
                                    game = GameLogic() # Reset
                                state = "PLAYING"
                            elif btn.action_code == 'PAUSE':
                                state = "PAUSED"
                            elif btn.action_code == 'SETTINGS':
                                state = "SETTINGS"
                            elif btn.action_code == 'HIGHSCORE':
                                state = "HIGHSCORES"

            # Keyboard Interactions
            if state == "PLAYING" and not game.game_over:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        if game.valid_move(game.current_piece, dx=-1):
                            game.current_piece.x -= 1
                    elif event.key == pygame.K_RIGHT:
                        if game.valid_move(game.current_piece, dx=1):
                            game.current_piece.x += 1
                    elif event.key == pygame.K_DOWN:
                        if game.valid_move(game.current_piece, dy=1):
                            game.current_piece.y += 1
                    elif event.key == pygame.K_UP:
                        old_matrix = game.current_piece.matrix
                        game.current_piece.rotate()
                        if not game.valid_move(game.current_piece):
                            game.current_piece.matrix = old_matrix

        # --- GAME UPDATE ---
        if state == "PLAYING" and not game.game_over:
            if fall_time >= game.fall_speed:
                if game.valid_move(game.current_piece, dy=1):
                    game.current_piece.y += 1
                else:
                    # Lock piece
                    did_clear = game.lock_piece()
                    if did_clear and sfx_on: play_sound('clear')
                    elif sfx_on: play_sound('lock')
                    
                    if game.game_over:
                        state = "GAMEOVER"
                        if sfx_on: play_sound('gameover')
                fall_time = 0

        # --- RENDERING ---
        screen.fill(BLACK)
        
        # Draw Game Area
        draw_grid(screen, game.grid)
        if state != "GAMEOVER":
            draw_piece(screen, game.current_piece)
        
        # Draw Side Panel (Passing game.next_piece for the preview)
        panel.draw(game.score, game.level, state, game.next_piece)

        # Draw Overlays based on State
        if state == "GAMEOVER":
            ov_surf = pygame.Surface((GRID_WIDTH, GRID_HEIGHT), pygame.SRCALPHA)
            ov_surf.fill((0, 0, 0, 150))
            screen.blit(ov_surf, (0,0))
            txt = font.render("GAME OVER", True, RED)
            screen.blit(txt, (GRID_WIDTH//2 - 50, GRID_HEIGHT//2))
        
        elif state == "SETTINGS":
            # Simple settings rendering
            pygame.draw.rect(screen, BLACK, (50, 200, 200, 150))
            pygame.draw.rect(screen, WHITE, (50, 200, 200, 150), 2)
            txt = font.render(f"Music: {'ON' if music_on else 'OFF'}", True, WHITE)
            screen.blit(txt, (70, 230))
            txt2 = font.render("Press Start to exit", True, GRAY)
            screen.blit(txt2, (70, 300))

        elif state == "HIGHSCORES":
             # Simple high score rendering
            pygame.draw.rect(screen, BLACK, (50, 200, 200, 150))
            pygame.draw.rect(screen, WHITE, (50, 200, 200, 150), 2)
            txt = font.render(f"High Score: {game.high_score}", True, YELLOW)
            screen.blit(txt, (70, 250))

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
