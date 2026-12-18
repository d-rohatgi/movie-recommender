import unittest

from src.baseline import fit_movie_mean
from src import ranking


class RecommendMoviesTests(unittest.TestCase):
    def setUp(self):
        # A and C score 4.5, B scores 5, D scores 4.25, and E scores 3.
        # The overall mean is 43 / 10 = 4.3, between A/C and D.
        self.model = fit_movie_mean([
            ("viewer-a", "A", 4),
            ("viewer-b", "A", 5),
            ("viewer-a", "B", 5),
            ("viewer-a", "C", 4),
            ("viewer-b", "C", 5),
            ("viewer-a", "D", 4),
            ("viewer-b", "D", 4),
            ("viewer-c", "D", 4),
            ("viewer-d", "D", 5),
            ("viewer-a", "E", 3),
        ])

    def test_filters_both_viewers_seen_movies_before_limiting(self):
        result = ranking.recommend_movies(
            self.model, ["B", "A", "E", "D", "C"], {"A"}, {"B"}, 2
        )

        self.assertEqual(result, ["C", "D"])

    def test_breaks_score_ties_alphabetically(self):
        result = ranking.recommend_movies(
            self.model, ["C", "A"], set(), set(), 2
        )

        self.assertEqual(result, ["A", "C"])

    def test_unknown_candidate_uses_the_fitted_fallback(self):
        result = ranking.recommend_movies(
            self.model, ["E", "unknown", "D"], set(), set(), 3
        )

        self.assertEqual(result, ["unknown", "D", "E"])

    def test_returns_available_movies_when_fewer_than_k_qualify(self):
        result = ranking.recommend_movies(
            self.model, ["A", "B"], {"B"}, set(), 5
        )

        self.assertEqual(result, ["A"])

    def test_returns_empty_when_all_candidates_have_been_seen(self):
        result = ranking.recommend_movies(
            self.model, ["A", "B", "C"], {"A"}, {"B", "C"}, 2
        )

        self.assertEqual(result, [])

    def test_returns_empty_for_no_candidates(self):
        result = ranking.recommend_movies(
            self.model, iter(()), set(), set(), 2
        )

        self.assertEqual(result, [])

    def test_returns_empty_when_zero_movies_are_requested(self):
        result = ranking.recommend_movies(
            self.model, ["A", "B"], set(), set(), 0
        )

        self.assertEqual(result, [])

    def test_ranks_only_supplied_candidates_from_an_iterator(self):
        result = ranking.recommend_movies(
            self.model, iter(["E", "D"]), set(), set(), 2
        )

        self.assertEqual(result, ["D", "E"])


class SimilarMoviesTests(unittest.TestCase):
    def setUp(self):
        self.favorite = (1, 0)
        self.candidates = {
            "Z": (1, 0),
            "Y": (1, 0),
            "C": (4, 3),
            "B": (4, 3),
            "A": (0, 1),
        }

    def shortlist(self, k):
        return ranking.similar_movies(self.favorite, self.candidates, {"Y"}, {"Z"}, k)

    def test_filters_both_histories_and_breaks_ties(self):
        self.assertEqual(self.shortlist(2), ["B", "C"])

    def test_limit_one(self):
        self.assertEqual(self.shortlist(1), ["B"])

    def test_zero_limit(self):
        self.assertEqual(self.shortlist(0), [])

    def test_large_limit(self):
        self.assertEqual(self.shortlist(10), ["B", "C", "A"])

    def test_reference_changes_ranking(self):
        result = ranking.similar_movies((0, 1), self.candidates, {"Y"}, {"Z"}, 1)
        self.assertEqual(result, ["A"])

    def test_seen_film_outside_candidates(self):
        result = ranking.similar_movies(self.favorite, self.candidates, {"X", "Y"}, {"Z"}, 1)
        self.assertEqual(result, ["B"])

    def test_keeps_catalog_for_next_request(self):
        original = self.candidates.copy()
        self.shortlist(2)
        self.assertEqual(self.candidates, original)
