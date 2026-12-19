import unittest

from src.scoring import score_movies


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


if __name__ == "__main__":
    unittest.main()
