import unittest

from src.similarity import dot_product, manhattan_distance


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


class DotProductTests(unittest.TestCase):
    def test_each_feature_contributes(self):
        self.assertEqual(dot_product((1, 3), (2, 1)), 5)

    def test_zero_difference(self):
        self.assertEqual(dot_product((2, 1, 0.8), (2, 1, 0)), 5)

    def test_fractional_weight(self):
        self.assertAlmostEqual(dot_product((2, 1, 0.4), (1, 0, 5)), 4)

    def test_signed_coordinates(self):
        self.assertEqual(dot_product((2, -3), (1, 2)), -4)

    def test_requires_equal_dimensions(self):
        with self.assertRaises(ValueError):
            dot_product((1, 2), (3,))


if __name__ == "__main__":
    unittest.main()
