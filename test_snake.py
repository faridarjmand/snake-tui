import random
import unittest
from unittest.mock import patch
from snake import open_profile, profile_lines
from snake import Game, UP, LEFT, RIGHT, board_size

class SnakeTests(unittest.TestCase):
    def test_profile_shortcuts(self):
        with patch("snake.webbrowser.open_new_tab") as open_tab:
            self.assertTrue(open_profile(ord("L")))
            open_tab.assert_called_with("https://www.linkedin.com/in/faridarjmand/")
            self.assertTrue(open_profile(ord("g")))
            open_tab.assert_called_with("https://github.com/faridarjmand")
            self.assertTrue(open_profile(ord("f")))
            open_tab.assert_called_with("https://farid.wtf/")
            self.assertFalse(open_profile(-1))
            self.assertFalse(open_profile(ord("p")))
            self.assertTrue(all(len(line) < 34 for line in profile_lines(34)))

    def setUp(self):
        self.game = Game(8, 12, random.Random(42))

    def test_board_fills_terminal(self):
        self.assertEqual(board_size(40, 120), (31, 59))
        self.assertEqual(board_size(55, 180), (46, 89))
        self.assertEqual(board_size(15, 34), (6, 16))

    def test_move(self):
        old = self.game.snake[0]
        self.game.food = (0, 0)
        self.game.step()
        self.assertEqual(self.game.snake[0], (old[0], old[1] + 1))
        self.assertEqual(len(self.game.snake), 3)

    def test_no_reverse(self):
        self.game.food = (0, 0)
        self.game.step(LEFT)
        self.assertEqual(self.game.direction, RIGHT)

    def test_eat_and_speed(self):
        y, x = self.game.snake[0]
        self.game.food = (y, x + 1)
        delay = self.game.delay
        self.game.step()
        self.assertEqual(self.game.score, 1)
        self.assertEqual(len(self.game.snake), 4)
        self.assertLess(self.game.delay, delay)
        self.assertNotIn(self.game.food, self.game.snake)

    def test_wall(self):
        self.game.snake = [(0, 5), (1, 5), (2, 5)]
        self.game.step(UP)
        self.assertEqual(self.game.state, "lost")

    def test_tail_can_be_entered(self):
        self.game.snake = [(3, 3), (3, 4), (4, 4), (4, 3)]
        self.game.direction = LEFT
        self.game.food = (0, 0)
        self.game.step((1, 0))
        self.assertEqual(self.game.state, "playing")

    def test_self_collision(self):
        self.game.snake = [(3, 3), (3, 4), (4, 4), (4, 3), (4, 2)]
        self.game.direction = LEFT
        self.game.food = (0, 0)
        self.game.step((1, 0))
        self.assertEqual(self.game.state, "lost")

    def test_full_board(self):
        self.game.snake = [(y, x) for y in range(8) for x in range(12)]
        self.assertIsNone(self.game.spawn_food())

if __name__ == "__main__":
    unittest.main()
