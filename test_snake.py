import random
import unittest
from snake import Game, UP, LEFT, RIGHT, board_size

class SnakeTests(unittest.TestCase):
    def setUp(self):
        self.game = Game(8, 12, random.Random(42))

    def test_board_fills_terminal(self):
        self.assertEqual(board_size(40, 120), (35, 59))
        self.assertEqual(board_size(55, 180), (50, 89))
        self.assertEqual(board_size(15, 34), (10, 16))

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
