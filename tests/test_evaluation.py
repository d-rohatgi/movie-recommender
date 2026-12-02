import unittest

from src.evaluation import mean_absolute_error


class MeanAbsoluteErrorTests(unittest.TestCase):
    def test_averages_distances_row_by_row(self):
        self.assertAlmostEqual(mean_absolute_error([1, 4, 5], [3, 3, 4]), 4 / 3)

    def test_perfect_predictions(self):
        self.assertEqual(mean_absolute_error([2, 5], [2, 5]), 0.0)

    def test_zero_is_an_observed_value(self):
        self.assertEqual(mean_absolute_error([0], [1]), 1.0)

    def test_empty_evaluation(self):
        with self.assertRaises(ValueError):
            mean_absolute_error([], [])

    def test_requires_one_prediction_per_rating(self):
        for actual, predicted in [([2], [2, 3]), ([2, 3], [2])]:
            with self.subTest(actual=actual, predicted=predicted):
                with self.assertRaises(ValueError):
                    mean_absolute_error(actual, predicted)
