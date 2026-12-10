import math
import unittest

from src.similarity import (
    cosine_similarity,
    dot_product,
    euclidean_norm,
    manhattan_distance,
    normalize,
    weighted_manhattan_distance,
)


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


class VectorTests(unittest.TestCase):
    def test_zero_length(self):
        self.assertEqual(euclidean_norm((0, 0, 0)), 0)

    def test_signed_coordinates(self):
        self.assertAlmostEqual(euclidean_norm((2, -1, 2)), 3)

    def test_fractional_length(self):
        self.assertAlmostEqual(euclidean_norm((0.3, 0.4)), 0.5)

    def test_zero_has_no_direction(self):
        with self.assertRaises(ValueError):
            normalize((0, 0, 0))

    def test_preserves_direction(self):
        result = normalize((-5, 12))
        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 2)
        self.assertAlmostEqual(result[0], -5 / 13)
        self.assertAlmostEqual(result[1], 12 / 13)

    def test_unit_length(self):
        self.assertAlmostEqual(math.hypot(*normalize((1, -2, 3))), 1)


class CosineSimilarityTests(unittest.TestCase):
    def test_positive_scaling_preserves_direction(self):
        self.assertAlmostEqual(cosine_similarity((2, 1), (4, 2)), 1.0)

    def test_orthogonal_movies(self):
        self.assertAlmostEqual(cosine_similarity((1, 0), (0, 1)), 0.0)

    def test_shared_feature(self):
        self.assertAlmostEqual(cosine_similarity((1, 0, 1), (0, 1, 1)), 0.5)

    def test_zero_vector(self):
        for pair in [((0, 0), (1, 2)), ((1, 2), (0, 0))]:
            with self.subTest(pair=pair), self.assertRaises(ValueError):
                cosine_similarity(*pair)

    def test_unequal_dimensions(self):
        with self.assertRaises(ValueError):
            cosine_similarity((1, 2), (1,))


if __name__ == "__main__":
    unittest.main()
