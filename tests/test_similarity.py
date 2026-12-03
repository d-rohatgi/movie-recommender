import unittest

from src.similarity import manhattan_distance


class ManhattanDistanceTests(unittest.TestCase):
    def test_identical_films(self):
        self.assertEqual(manhattan_distance((4, 1), (4, 1)), 0)

    def test_differences_do_not_cancel(self):
        self.assertEqual(manhattan_distance((3, 1, 4), (2, 2, 4)), 2)

    def test_swapping_films_preserves_distance(self):
        first = (1, 5)
        second = (3, 2)
        self.assertEqual(manhattan_distance(first, second), 5)
        self.assertEqual(manhattan_distance(second, first), 5)


if __name__ == "__main__":
    unittest.main()
