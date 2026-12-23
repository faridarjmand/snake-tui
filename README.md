<div align="center">

# 🐍 Snake TUI

**Nokia nostalgia, straight in your terminal.**

A retro Snake game written in pure Python, with a fullscreen, keyboard-driven terminal interface. No game engine. No extra dependencies on macOS or Linux.

![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/UI-curses-20a65a)
![Dependencies](https://img.shields.io/badge/dependencies-zero-20a65a)

![Snake TUI gameplay](docs/gameplay.svg)

*Captured from a live game running in an 80 × 26 terminal.*

</div>

## Features

- Classic Snake gameplay with increasing difficulty as your score grows.
- Responsive game board that fills the terminal window.
- Retro green terminal graphics with a golden food marker.
- Session best score, pause, restart, and win/game-over states.
- Arrow keys and WASD support, with no external packages on macOS/Linux.

## Quick start

Requires **Python 3.10+** and a terminal at least **34 columns × 15 rows**.

```bash
git clone https://github.com/faridarjmand/snake-tui.git ~/snake-tui
cd ~/snake-tui
python3 snake.py
```

On Windows, use WSL or install `windows-curses` with `python -m pip install windows-curses` and run the game with `python snake.py`.

## Run from anywhere

Make Snake a shell command so you can launch it without changing directories. Add this alias to your shell configuration (adjust the path if you cloned it somewhere else):

**Bash** (`~/.bashrc`):

```bash
cat >> ~/.bashrc <<'SNAKE'
alias snake='python3 "$HOME/snake-tui/snake.py"'
SNAKE
source ~/.bashrc
```

**Zsh** (`~/.zshrc`, the default shell on modern macOS):

```zsh
cat >> ~/.zshrc <<'SNAKE'
alias snake='python3 "$HOME/snake-tui/snake.py"'
SNAKE
source ~/.zshrc
```

Then, from any directory:

```bash
snake
```

If your project is already at `~/project/snake-tui`, use `$HOME/project/snake-tui/snake.py` in the alias instead. For Bash login shells on macOS, make sure your `~/.bash_profile` sources `~/.bashrc`, or place the alias directly in `~/.bash_profile`.

## Controls

| Key | Action |
| --- | --- |
| `↑` `↓` `←` `→` / `w` `a` `s` `d` | Move |
| `P` or `Space` | Pause / resume |
| `R` | Restart the round |
| `L` / `G` / `F` | Open LinkedIn / GitHub / website (pauses gameplay) |
| `Q` or `Esc` | Quit |

Eat the food (`**`) to grow your snake (`@@` / `[]`) and earn points. Avoid walls and your own body. The game accelerates as you score. Resize your terminal for a bigger board; resizing starts a new round but preserves your session best.

## Development

```bash
python3 -m unittest -v
```

Read [the development guide](docs/DEVELOPMENT.md) for the architecture and test coverage. See [the changelog](CHANGELOG.md) for updates.

If this brings back memories of the old Nokia Snake, a ⭐ is always appreciated!

## Creator

**Farid Arjmand Manesh** · DevOps, SRE & Platform Engineering

[Website](https://farid.wtf/) · [Interactive portfolio](https://faridarjmand.github.io/) · [LinkedIn](https://www.linkedin.com/in/faridarjmand/) · [GitHub](https://github.com/faridarjmand)
