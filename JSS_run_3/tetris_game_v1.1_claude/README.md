# Tetris Game

A fully-featured Tetris game implementation in Python using Pygame.

## Features

### Core Gameplay
- Classic 10x20 Tetris grid
- All 7 standard tetromino pieces (I, O, T, S, Z, J, L)
- **Next piece preview** - See the upcoming piece before it spawns
- Smooth piece movement with arrow keys
- Piece rotation (clockwise with UP arrow, counter-clockwise with Z)
- Collision detection with walls, floor, and placed pieces
- Automatic piece falling with increasing speed
- Row clearing with score multipliers
- Soft drop (DOWN arrow) and hard drop (SPACE)

### Scoring & Progression
- Score tracking with point multipliers:
  - Single line: 100 points × level
  - Double line: 300 points × level
  - Triple line: 500 points × level
  - Tetris (4 lines): 800 points × level
- Level progression (increases every 10 lines)
- Progressive speed increase per level
- Session high score tracking
- Persistent all-time high scores (stored in JSON file)

### User Interface
- Clean, modern interface with control panel
- **Next piece preview box** - Displays upcoming piece below the game grid
- Real-time score, level, and lines display
- Game status indicator
- Control buttons:
  - Start/New Game
  - Pause/Resume
  - Reset
  - Settings
  - High Scores

### Settings Menu
- Toggle background music on/off
- Toggle sound effects on/off
- Adjustable music volume slider
- Adjustable sound effects volume slider

### High Score System
- Top 10 all-time high scores
- Persistent storage across sessions
- Date and time stamping
- Automatic save on game over

### Audio (Optional)
- Background music support
- Sound effects for:
  - Piece movement
  - Piece rotation
  - Piece placement
  - Row clearing
  - Game over

## Requirements

- Python 3.7 or higher
- Pygame 2.0 or higher

## Installation

1. Ensure Python 3.7+ is installed on your system
2. Install Pygame:
   ```bash
   pip install pygame
   ```

3. Extract all game files to a folder

## Running the Game

Simply run the main script:

```bash
python main.py
```

## Controls

### Keyboard Controls
- **LEFT ARROW**: Move piece left
- **RIGHT ARROW**: Move piece right
- **DOWN ARROW**: Soft drop (move down faster)
- **UP ARROW**: Rotate piece clockwise
- **Z**: Rotate piece counter-clockwise
- **SPACE**: Hard drop (instant drop to bottom)
- **P** or **ESC**: Pause/Resume game

### Mouse Controls
- Click buttons in the control panel
- Adjust sliders in settings menu

## Game Rules

1. Pieces fall from the top of the grid
2. Use arrow keys to move and rotate pieces
3. Complete horizontal rows to clear them
4. Cleared rows award points (more lines = more points)
5. Game speeds up as you level up
6. Game ends when a new piece can't spawn due to stacked pieces

## Randomizer

The game uses an intelligent randomizer that ensures:
- No piece appears more than 2 times consecutively
- Fair distribution of all piece types

## File Structure

```
tetris/
├── main.py                    # Entry point
├── constants.py               # Game constants and configuration
├── tetromino.py              # Tetromino piece class
├── grid.py                   # Game grid management
├── game_state.py             # Game state tracking
├── randomizer.py             # Piece generation
├── audio_manager.py          # Audio handling
├── high_score_manager.py     # High score persistence
├── ui_components.py          # UI elements (buttons, menus)
├── input_handler.py          # Keyboard/mouse input
├── renderer.py               # Drawing operations
├── game_controller.py        # Main game logic coordinator
├── high_scores.json          # High scores storage (created automatically)
└── audio/                    # Optional audio files folder
    ├── background.mp3        # Background music (optional)
    ├── move.wav             # Movement sound (optional)
    ├── rotate.wav           # Rotation sound (optional)
    ├── drop.wav             # Drop sound (optional)
    ├── clear.wav            # Row clear sound (optional)
    └── game_over.wav        # Game over sound (optional)
```

## Architecture

The game follows a modular architecture with clear separation of concerns:

- **Model**: Grid, Tetromino, GameState (game logic and data)
- **View**: Renderer, UI Components (presentation)
- **Controller**: GameController, InputHandler (coordination and input)

This design allows for:
- Easy maintenance and debugging
- Simple addition of new features
- Clear understanding of code structure
- Reusable components

## Adding Audio (Optional)

To enable audio:

1. Create an `audio` folder in the game directory
2. Add audio files with the following names:
   - `background.mp3` - Background music
   - `move.wav` - Movement sound
   - `rotate.wav` - Rotation sound
   - `drop.wav` - Piece placement sound
   - `clear.wav` - Row clearing sound
   - `game_over.wav` - Game over sound

The game will automatically detect and use these files if present. The game runs perfectly fine without audio files.

## Performance

The game is optimized to run smoothly on systems with:
- 1GHz CPU or higher
- Less than 200MB RAM usage
- 60 FPS target frame rate

## Extending the Game

The modular architecture makes it easy to add new features:

- **New piece types**: Add to `constants.py` SHAPES dictionary
- **New game modes**: Extend `GameState` class
- **Visual effects**: Enhance `Renderer` class
- **Power-ups**: Add to `GameController` logic
- **Multiplayer**: Create new controller for networked play

## Troubleshooting

### Game won't start
- Ensure Pygame is installed: `pip install pygame`
- Check Python version: `python --version` (should be 3.7+)

### No sound
- Audio is optional and requires files in the `audio` folder
- Game works perfectly without audio

### Performance issues
- Close other applications
- Reduce system load
- The game should run smoothly on most modern systems

## Credits

Developed as a modular Python implementation of the classic Tetris game.

## License

This is an educational project. Tetris is a registered trademark of The Tetris Company.
