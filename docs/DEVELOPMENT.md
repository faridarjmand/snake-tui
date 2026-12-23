# Development guide

Snake TUI is a small, dependency-free terminal game on macOS and Linux.

## Project layout

- `snake.py`: game rules, rendering, input, and main loop.
- `test_snake.py`: unit tests for the game engine and responsive board dimensions.
- `docs/gameplay.svg`: a captured terminal frame used in the README.

## Architecture

`Game` tracks the grid, snake body, direction, food, score, and game state. `step()` advances the simulation one cell at a time; it rejects immediate reversals and detects wall/body collisions.

The `curses` interface is separate from the game engine. It reads keyboard events, renders the current state, adapts the board to terminal dimensions, and advances the game using a monotonic timer. The minimum terminal dimensions leave enough space for controls and the scoreboard.

## Local checks

```bash
python3 -m unittest -v
python3 snake.py
```

For UI changes, exercise movement, pause/resume, restarting, quitting, and resizing the terminal in addition to the automated tests.
