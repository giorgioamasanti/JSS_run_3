"""
Main entry point for Tetris game.
"""

import pygame
import sys
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, FPS
from game_controller import GameController
from input_handler import InputHandler
from renderer import Renderer


def main():
    """Main game loop."""
    # Initialize Pygame
    pygame.init()
    
    # Create window
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Tetris")
    
    # Create clock for FPS control
    clock = pygame.time.Clock()
    
    # Initialize game components
    game_controller = GameController()
    input_handler = InputHandler()
    renderer = Renderer(screen)
    
    # Main game loop
    running = True
    while running:
        current_time = pygame.time.get_ticks()
        
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # Let UI components handle events first
            if game_controller.settings_menu.visible:
                game_controller.settings_menu.handle_event(event)
            elif game_controller.high_score_display.visible:
                game_controller.high_score_display.handle_event(event)
            else:
                # Handle control panel events
                game_controller.control_panel.handle_event(event)
                
                # Handle game input
                action = input_handler.handle_event(event, game_controller.game_state)
                if action:
                    game_controller.handle_action(action)
        
        # Get continuous actions (held keys)
        if not game_controller.settings_menu.visible and not game_controller.high_score_display.visible:
            continuous_action = input_handler.get_continuous_actions(
                game_controller.game_state, current_time
            )
            if continuous_action:
                game_controller.handle_action(continuous_action)
        
        # Update game state
        game_controller.update(current_time)
        
        # Render everything
        renderer.draw_all(
            game_controller.grid,
            game_controller.current_piece,
            game_controller.next_piece,
            game_controller.game_state,
            game_controller.control_panel,
            game_controller.settings_menu,
            game_controller.high_score_display
        )
        
        # Update display
        pygame.display.flip()
        
        # Maintain frame rate
        clock.tick(FPS)
    
    # Cleanup
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
