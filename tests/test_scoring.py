import unittest

import numpy as np

from src.scoring import score_movies, score_viewer


class ScoreMoviesTests(unittest.TestCase):
    def test_suspense_only(self):
        weights = [[2, 0], [1, 3], [4, 1]]
        self.assertEqual(score_movies([[0, 0, 2]], weights), [[8, 2]])

    def test_several_movies_and_viewers(self):
        movies = [[3, 2, 0], [1, 4, 0], [1, 0, 2]]
        weights = [[2, 0], [1, 3], [4, 1]]
        self.assertEqual(score_movies(movies, weights), [[8, 6], [6, 12], [10, 2]])

    def test_one_viewer_keeps_a_column(self):
        self.assertEqual(score_movies([[1, 2], [0, 3]], [[2], [1]]), [[4], [3]])

    def test_empty_catalog(self):
        self.assertEqual(score_movies([], [[2, 0], [1, 3]]), [])


class ScoreViewerTests(unittest.TestCase):
    def test_each_column_matches_python_reference(self):
        movies = np.array([[3, 2], [1, 4], [0, 3]])
        weights = np.array([[2, 0], [1, 3]])
        expected = np.array(score_movies(movies.tolist(), weights.tolist()))
        for viewer in range(2):
            with self.subTest(viewer=viewer):
                np.testing.assert_array_equal(
                    score_viewer(movies, weights, viewer), expected[:, [viewer]]
                )

    def test_empty_catalog_keeps_viewer_axis(self):
        movies = np.empty((0, 2))
        weights = np.array([[2], [1]])
        self.assertEqual(score_viewer(movies, weights, 0).shape, (0, 1))


if __name__ == "__main__":
    unittest.main()
