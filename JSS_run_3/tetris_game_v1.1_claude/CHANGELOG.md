CHANGELOG
=========

Version 1.1.0 - Next Piece Preview
-----------------------------------
Date: 2026-02-16

NEW FEATURES:
+ Added next piece preview display
  - Shows the upcoming tetromino piece before it spawns
  - Displayed in a dedicated preview box below the main grid
  - Visually consistent with game pieces (same colors and 3D effects)
  - Accurately shows the exact piece that will spawn next
  - Automatically updates when a new piece is generated

TECHNICAL CHANGES:
+ Modified renderer.py:
  - Added draw_next_piece() method
  - Updated draw_all() signature to accept next_piece parameter
  - Preview box centered below the grid with "NEXT" label
  - Piece automatically centered within the preview box

+ Modified main.py:
  - Updated renderer.draw_all() call to pass next_piece

+ Updated documentation:
  - README.md: Added next piece preview to features
  - QUICKSTART.txt: Added to features list

BACKWARD COMPATIBILITY:
✓ All existing features continue to work
✓ No breaking changes to game mechanics
✓ No changes to controls or user interface layout
✓ Game state and scoring unchanged

-----------------------------------

Version 1.0.0 - Initial Release
--------------------------------
Date: 2026-02-16

FEATURES:
+ Complete Tetris implementation
+ All 7 classic tetromino pieces
+ 10x20 game grid
+ Full collision detection
+ Row clearing with scoring
+ Progressive difficulty (level system)
+ High score tracking (session and persistent)
+ Settings menu (audio controls)
+ Pause/Resume functionality
+ Optional background music and sound effects
+ Modular, extensible architecture
