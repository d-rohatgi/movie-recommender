import unittest

from src.similarity import dot_product, manhattan_distance, weighted_manhattan_distance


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


class WeightedDistanceTests(unittest.TestCase):
    def test_worked_example(self):
        self.assertEqual(weighted_manhattan_distance((4, 2, 5), (2, 3, 5), (2, 1, 0.5)), 5)

    def test_fractional_weight(self):
        self.assertAlmostEqual(weighted_manhattan_distance((1, 4), (3, 1), (2, 0.5)), 5.5)

    def test_zero_weight_ignores_a_difference(self):
        self.assertEqual(weighted_manhattan_distance((3, 5), (3, 0), (1, 0)), 0)

    def test_mismatched_dimensions(self):
        for vectors in [((1,), (2, 3), (1,)), ((1, 2), (3,), (1,)), ((1,), (2,), (1, 2))]:
            with self.subTest(vectors=vectors):
                with self.assertRaises(ValueError):
                    weighted_manhattan_distance(*vectors)


if __name__ == "__main__":
    unittest.main()
