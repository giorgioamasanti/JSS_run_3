# Tetris Game - Software Architecture Plan

## Overview
A modular Tetris game implementation in Python using Pygame, following object-oriented design principles.

## Module Structure

### 1. constants.py
- Game configuration constants (grid size, colors, speeds, scoring)
- Tetromino shapes and color definitions
- File paths for assets

### 2. tetromino.py
- Tetromino class: Represents individual game pieces
- Attributes: shape, color, position, rotation state
- Methods: rotate(), move(), get_cells()

### 3. grid.py
- Grid class: Manages the 10x20 game board
- Tracks occupied cells and their colors
- Methods: is_valid_position(), place_piece(), clear_rows(), is_game_over()

### 4. game_state.py
- GameState class: Manages overall game state
- Tracks: score, level, game status (playing, paused, game over)
- Methods: update_score(), increase_level(), get_fall_speed()

### 5. randomizer.py
- Randomizer class: Generates tetromino pieces
- Ensures no piece appears 3+ times consecutively
- Methods: get_next_piece()

### 6. audio_manager.py
- AudioManager class: Handles music and sound effects
- Methods: play_music(), play_sound(), set_volume(), toggle_music()

### 7. ui_components.py
- UI elements: buttons, panels, menus
- ControlPanel class: Start, pause, reset buttons
- SettingsMenu class: Volume controls, toggle options
- HighScoreDisplay class: Shows high scores

### 8. high_score_manager.py
- HighScoreManager class: Manages persistent high scores
- Methods: load_scores(), save_score(), get_top_scores()
- Uses JSON file for storage

### 9. renderer.py
- Renderer class: Handles all drawing operations
- Methods: draw_grid(), draw_piece(), draw_ui(), draw_menu()

### 10. input_handler.py
- InputHandler class: Processes keyboard and mouse input
- Maps keys to game actions
- Methods: handle_event(), get_action()

### 11. game_controller.py
- GameController class: Main game logic coordinator
- Integrates all modules
- Methods: update(), handle_input(), check_collisions()

### 12. main.py
- Entry point
- Initializes Pygame, creates GameController
- Main game loop

## Data Flow
1. main.py initializes all systems
2. GameController coordinates between modules
3. InputHandler captures user input
4. GameController updates game state
5. Renderer draws everything to screen
6. Loop continues at 60 FPS

## Key Design Principles
- Separation of concerns (logic, rendering, input separate)
- Single responsibility per class
- Easy to extend with new features
- Clear interfaces between modules
