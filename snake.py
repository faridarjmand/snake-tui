#!/usr/bin/env python3
"""Classic terminal Snake, powered by Python's standard-library curses."""
import curses
import random
import time
import webbrowser
from dataclasses import dataclass, field

Point = tuple[int, int]
UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
DIRECTIONS = {curses.KEY_UP: UP, curses.KEY_DOWN: DOWN, curses.KEY_LEFT: LEFT,
              curses.KEY_RIGHT: RIGHT, ord("w"): UP, ord("s"): DOWN,
              ord("a"): LEFT, ord("d"): RIGHT}


PROFILE_LINKS = {
    "l": ("LinkedIn", "https://www.linkedin.com/in/faridarjmand/", "linkedin.com/in/faridarjmand"),
    "g": ("GitHub", "https://github.com/faridarjmand", "github.com/faridarjmand"),
    "f": ("Website", "https://farid.wtf/", "farid.wtf"),
}

def open_profile(key):
    if key < 0 or key > 255:
        return False
    info = PROFILE_LINKS.get(chr(key).lower())
    if info is None:
        return False
    try:
        webbrowser.open_new_tab(info[1])
    except (webbrowser.Error, OSError):
        pass  # The visible URL remains available if no browser is configured.
    return True

def profile_lines(cols):
    for key, (_, url, short) in PROFILE_LINKS.items():
        prefix = f"[{key.upper()}] "
        yield prefix + (url if len(prefix + url) < cols else short)


@dataclass
class Game:
    height: int
    width: int
    rng: random.Random = field(default_factory=random.Random)
    snake: list[Point] = field(init=False)
    direction: Point = field(default=RIGHT, init=False)
    food: Point | None = field(init=False)
    score: int = field(default=0, init=False)
    state: str = field(default="playing", init=False)

    def __post_init__(self):
        if self.height < 6 or self.width < 8:
            raise ValueError("Board must be at least 6 by 8.")
        y, x = self.height // 2, self.width // 2
        self.snake = [(y, x), (y, x - 1), (y, x - 2)]
        self.food = self.spawn_food()

    def spawn_food(self):
        occupied = set(self.snake)
        free = [(y, x) for y in range(self.height) for x in range(self.width)
                if (y, x) not in occupied]
        return self.rng.choice(free) if free else None

    @property
    def delay(self):
        return max(0.06, 0.19 - self.score * 0.009)

    def step(self, requested: Point | None = None):
        if self.state != "playing":
            return
        if requested in (UP, DOWN, LEFT, RIGHT) and requested != tuple(-n for n in self.direction):
            self.direction = requested
        y, x = self.snake[0]
        dy, dx = self.direction
        head = (y + dy, x + dx)
        growing = head == self.food
        obstacles = self.snake if growing else self.snake[:-1]
        if not (0 <= head[0] < self.height and 0 <= head[1] < self.width) or head in obstacles:
            self.state = "lost"
            return
        self.snake.insert(0, head)
        if growing:
            self.score += 1
            self.food = self.spawn_food()
            if self.food is None:
                self.state = "won"
        else:
            self.snake.pop()


def safe_write(win, y, x, text, attr=0):
    try:
        if y >= 0 and x >= 0:
            rows, cols = win.getmaxyx()
            if y < rows and x < cols:
                win.addnstr(y, x, text, cols - x - (y == rows - 1), attr)
    except curses.error:
        pass


def centered(win, y, text, attr=0):
    _, cols = win.getmaxyx()
    safe_write(win, y, max(0, (cols - len(text)) // 2), text, attr)


def board_size(rows, cols):
    """Use all available terminal space, leaving room for HUD and borders."""
    return rows - 9, (cols - 2) // 2


def main(stdscr):
    try:
        curses.curs_set(0)
    except curses.error:
        pass
    stdscr.keypad(True)
    stdscr.timeout(30)
    green = food_color = 0
    if curses.has_colors():
        curses.start_color()
        try:
            curses.use_default_colors()
            background = -1
        except curses.error:
            background = curses.COLOR_BLACK
        curses.init_pair(1, curses.COLOR_GREEN, background)
        curses.init_pair(2, curses.COLOR_YELLOW, background)
        green, food_color = curses.color_pair(1), curses.color_pair(2)

    game = None
    paused, best = False, 0
    pending = None
    next_tick = time.monotonic()
    while True:
        # getch() may implicitly refresh a modified window in curses.
        # Read input before erasing so the previous frame stays visible.
        key = stdscr.getch()
        rows, cols = stdscr.getmaxyx()
        stdscr.erase()
        if key in (ord("q"), 27):
            return
        if rows < 15 or cols < 34:
            centered(stdscr, rows // 2, "Resize terminal to 34 x 15.")
            stdscr.refresh()
            next_tick = time.monotonic()
            continue

        height, width = board_size(rows, cols)
        if game is None or game.height != height or game.width != width or key in (ord("r"), ord("R")):
            game = Game(height, width)
            paused, pending = False, None
            next_tick = time.monotonic() + game.delay

        if open_profile(key):
            paused = True
            next_tick = time.monotonic() + game.delay
        if key in (ord("p"), ord(" ")):
            paused = not paused
            next_tick = time.monotonic() + game.delay
        if key in DIRECTIONS and pending is None and not paused and game.state == "playing":
            candidate = DIRECTIONS[key]
            if candidate != tuple(-n for n in game.direction):
                pending = candidate

        now = time.monotonic()
        if not paused and game.state == "playing" and now >= next_tick:
            game.step(pending)
            pending = None
            next_tick = now + game.delay
            best = max(best, game.score)

        top = 2
        left = (cols - (2 * game.width + 2)) // 2
        centered(stdscr, 0, f"S N A K E   /   SCORE {game.score:03d}   BEST {best:03d}", green | curses.A_BOLD)
        safe_write(stdscr, top, left, "+" + "-" * (2 * game.width) + "+", green)
        for y in range(game.height):
            safe_write(stdscr, top + 1 + y, left, "|", green)
            safe_write(stdscr, top + 1 + y, left + 2 * game.width + 1, "|", green)
        safe_write(stdscr, top + 1 + game.height, left, "+" + "-" * (2 * game.width) + "+", green)
        for i, (y, x) in enumerate(game.snake):
            safe_write(stdscr, top + 1 + y, left + 1 + x * 2, "@@" if i == 0 else "[]", green | curses.A_BOLD)
        if game.food:
            y, x = game.food
            safe_write(stdscr, top + 1 + y, left + 1 + x * 2, "**", food_color | curses.A_BOLD)

        centered(stdscr, top + game.height + 2, "Arrows / WASD   P pause   R restart   Q quit")
        centered(stdscr, rows - 4, "Created by Farid Arjmand Manesh", curses.A_DIM)
        for index, line in enumerate(profile_lines(cols)):
            centered(stdscr, rows - 3 + index, line, green | curses.A_UNDERLINE)
        if game.state != "playing":
            centered(stdscr, top + game.height // 2, " YOU WIN!  Press R " if game.state == "won" else " GAME OVER  Press R ", curses.A_REVERSE | curses.A_BOLD)
        elif paused:
            centered(stdscr, top + game.height // 2, " PAUSED  Press P ", curses.A_REVERSE | curses.A_BOLD)
        stdscr.refresh()


if __name__ == "__main__":
    curses.wrapper(main)
