# Snake TUI

A classic Nokia-style Snake game written in Python for the terminal. No third-party dependencies on macOS and Linux.

## Play

```bash
git clone https://github.com/faridarjmand/snake-tui.git
cd snake-tui
python3 snake.py
```

Requires Python 3.10+ and a terminal at least 34 columns by 15 rows. On Windows, install `windows-curses` or run in WSL.

- Arrow keys or **WASD**: steer
- **P** or **Space**: pause/resume
- **R**: restart
- **Q** or **Esc**: quit

The board fills your terminal window automatically. Resizing starts a new round while preserving your session best.

Eat food to grow and earn points. Avoid walls and your own body. The game accelerates as your score increases. Best score is kept for the current session.

Run tests with `python3 -m unittest -v`.
