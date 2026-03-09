"""
Renderer for drawing all game elements.
"""

import pygame
from constants import *


class Renderer:
    """Handles all drawing operations for the game."""
    
    def __init__(self, surface):
        """
        Initialize renderer.
        
        Args:
            surface: Pygame surface to draw on
        """
        self.surface = surface
        
        # Initialize fonts
        pygame.font.init()
        self.font = pygame.font.Font(None, 28)
        self.title_font = pygame.font.Font(None, 36)
        self.large_font = pygame.font.Font(None, 48)
    
    def draw_all(self, grid, current_piece, next_piece, game_state, control_panel, 
                 settings_menu, high_score_display):
        """
        Draw everything.
        
        Args:
            grid: Grid instance
            current_piece: Current Tetromino or None
            next_piece: Next Tetromino to spawn or None
            game_state: GameState instance
            control_panel: ControlPanel instance
            settings_menu: SettingsMenu instance
            high_score_display: HighScoreDisplay instance
        """
        # Clear screen
        self.surface.fill(BACKGROUND)
        
        # Draw grid
        self.draw_grid(grid, current_piece)
        
        # Draw next piece preview
        self.draw_next_piece(next_piece)
        
        # Draw control panel
        control_panel.draw(self.surface, self.font, self.title_font)
        
        # Draw game over overlay if needed
        if game_state.is_game_over():
            self.draw_game_over(game_state)
        
        # Draw menus (these go on top)
        settings_menu.draw(self.surface, self.font, self.title_font)
        high_score_display.draw(self.surface, self.font, self.title_font)
    
    def draw_grid(self, grid, current_piece):
        """
        Draw the game grid and current piece.
        
        Args:
            grid: Grid instance
            current_piece: Current Tetromino or None
        """
        # Draw grid background
        grid_width = GRID_WIDTH * CELL_SIZE
        grid_height = GRID_HEIGHT * CELL_SIZE
        grid_rect = pygame.Rect(GRID_X, GRID_Y, grid_width, grid_height)
        pygame.draw.rect(self.surface, GRID_COLOR, grid_rect)
        
        # Draw grid cells (placed pieces)
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                color = grid.get_cell_color(x, y)
                if color:
                    self.draw_cell(x, y, color)
        
        # Draw current piece
        if current_piece:
            cells = current_piece.get_cells()
            for x, y in cells:
                if y >= 0:  # Only draw visible cells
                    self.draw_cell(x, y, current_piece.color)
        
        # Draw grid lines
        for x in range(GRID_WIDTH + 1):
            start_pos = (GRID_X + x * CELL_SIZE, GRID_Y)
            end_pos = (GRID_X + x * CELL_SIZE, GRID_Y + grid_height)
            pygame.draw.line(self.surface, GRAY, start_pos, end_pos, 1)
        
        for y in range(GRID_HEIGHT + 1):
            start_pos = (GRID_X, GRID_Y + y * CELL_SIZE)
            end_pos = (GRID_X + grid_width, GRID_Y + y * CELL_SIZE)
            pygame.draw.line(self.surface, GRAY, start_pos, end_pos, 1)
        
        # Draw border
        pygame.draw.rect(self.surface, WHITE, grid_rect, 3)
    
    def draw_cell(self, grid_x, grid_y, color):
        """
        Draw a single cell.
        
        Args:
            grid_x: Grid column
            grid_y: Grid row
            color: RGB color tuple
        """
        pixel_x = GRID_X + grid_x * CELL_SIZE
        pixel_y = GRID_Y + grid_y * CELL_SIZE
        
        # Draw filled rectangle
        rect = pygame.Rect(pixel_x + 1, pixel_y + 1, CELL_SIZE - 2, CELL_SIZE - 2)
        pygame.draw.rect(self.surface, color, rect)
        
        # Draw highlight for 3D effect
        highlight_color = tuple(min(c + 40, 255) for c in color)
        pygame.draw.line(self.surface, highlight_color, 
                        (pixel_x + 2, pixel_y + 2),
                        (pixel_x + CELL_SIZE - 2, pixel_y + 2), 2)
        pygame.draw.line(self.surface, highlight_color,
                        (pixel_x + 2, pixel_y + 2),
                        (pixel_x + 2, pixel_y + CELL_SIZE - 2), 2)
        
        # Draw shadow
        shadow_color = tuple(max(c - 40, 0) for c in color)
        pygame.draw.line(self.surface, shadow_color,
                        (pixel_x + CELL_SIZE - 2, pixel_y + 2),
                        (pixel_x + CELL_SIZE - 2, pixel_y + CELL_SIZE - 2), 2)
        pygame.draw.line(self.surface, shadow_color,
                        (pixel_x + 2, pixel_y + CELL_SIZE - 2),
                        (pixel_x + CELL_SIZE - 2, pixel_y + CELL_SIZE - 2), 2)
    
    def draw_next_piece(self, next_piece):
        """
        Draw the next piece preview box.
        
        Args:
            next_piece: Next Tetromino to spawn or None
        """
        if not next_piece:
            return
        
        # Calculate preview box position (below the grid, centered)
        preview_width = 6 * CELL_SIZE
        preview_height = 6 * CELL_SIZE
        preview_x = GRID_X + (GRID_WIDTH * CELL_SIZE - preview_width) // 2
        preview_y = GRID_Y + GRID_HEIGHT * CELL_SIZE + 20
        
        # Draw preview box background
        preview_rect = pygame.Rect(preview_x, preview_y, preview_width, preview_height)
        pygame.draw.rect(self.surface, GRID_COLOR, preview_rect)
        pygame.draw.rect(self.surface, WHITE, preview_rect, 2)
        
        # Draw "NEXT" label
        label = self.font.render("NEXT", True, WHITE)
        label_rect = label.get_rect(centerx=preview_x + preview_width // 2, 
                                     bottom=preview_y - 5)
        self.surface.blit(label, label_rect)
        
        # Get the piece cells (rotation 0)
        cells = next_piece.shapes[0]
        
        # Calculate bounding box of the piece to center it
        if cells:
            min_x = min(x for x, y in cells)
            max_x = max(x for x, y in cells)
            min_y = min(y for x, y in cells)
            max_y = max(y for x, y in cells)
            
            piece_width = (max_x - min_x + 1) * CELL_SIZE
            piece_height = (max_y - min_y + 1) * CELL_SIZE
            
            # Center the piece in the preview box
            offset_x = preview_x + (preview_width - piece_width) // 2 - min_x * CELL_SIZE
            offset_y = preview_y + (preview_height - piece_height) // 2 - min_y * CELL_SIZE
            
            # Draw each cell of the piece
            for dx, dy in cells:
                pixel_x = offset_x + dx * CELL_SIZE
                pixel_y = offset_y + dy * CELL_SIZE
                
                # Draw filled rectangle
                rect = pygame.Rect(pixel_x + 1, pixel_y + 1, CELL_SIZE - 2, CELL_SIZE - 2)
                pygame.draw.rect(self.surface, next_piece.color, rect)
                
                # Draw highlight for 3D effect
                highlight_color = tuple(min(c + 40, 255) for c in next_piece.color)
                pygame.draw.line(self.surface, highlight_color, 
                                (pixel_x + 2, pixel_y + 2),
                                (pixel_x + CELL_SIZE - 2, pixel_y + 2), 2)
                pygame.draw.line(self.surface, highlight_color,
                                (pixel_x + 2, pixel_y + 2),
                                (pixel_x + 2, pixel_y + CELL_SIZE - 2), 2)
                
                # Draw shadow
                shadow_color = tuple(max(c - 40, 0) for c in next_piece.color)
                pygame.draw.line(self.surface, shadow_color,
                                (pixel_x + CELL_SIZE - 2, pixel_y + 2),
                                (pixel_x + CELL_SIZE - 2, pixel_y + CELL_SIZE - 2), 2)
                pygame.draw.line(self.surface, shadow_color,
                                (pixel_x + 2, pixel_y + CELL_SIZE - 2),
                                (pixel_x + CELL_SIZE - 2, pixel_y + CELL_SIZE - 2), 2)
    
    def draw_game_over(self, game_state):
        """
        Draw game over overlay.
        
        Args:
            game_state: GameState instance
        """
        # Semi-transparent overlay
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        self.surface.blit(overlay, (0, 0))
        
        # Game over text
        game_over_text = self.large_font.render("GAME OVER", True, RED)
        text_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 50))
        self.surface.blit(game_over_text, text_rect)
        
        # Final score
        score_text = self.title_font.render(f"Final Score: {game_state.score}", True, WHITE)
        score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 10))
        self.surface.blit(score_text, score_rect)
        
        # Instructions
        instructions = self.font.render("Click 'New Game' or 'Reset' to play again", True, WHITE)
        inst_rect = instructions.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 60))
        self.surface.blit(instructions, inst_rect)
