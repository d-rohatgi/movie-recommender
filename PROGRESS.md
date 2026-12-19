# Progress

| Date | Step | Status | Evidence |
| --- | --- | --- | --- |
| 2026-11-16 | Chapter 1.1: observations, predictions, and a movie-mean baseline | Lesson introduced; discussion in progress | [Notes and synthetic worked example](chapters/01-foundations/01-observations-and-baselines.md) |
| 2026-11-16 | Chapter 1.1 — fitting, held-out evaluation, and missing movie history | Worked example covered | [Synthetic held-out calculation and fallback](chapters/01-foundations/01-observations-and-baselines.md#fitting-and-evaluation) |
| 2026-11-16 | Chapter 1.1 — movie-mean prediction functions | Implemented and tested | [Baseline](src/baseline.py), [five synthetic tests](tests/test_baseline.py) |
| 2026-11-20 | Chapter 1.1 — evaluate an implemented prediction | Synthetic example executed | [Verified prediction of 4.0 and absolute error of 2.0](chapters/01-foundations/01-observations-and-baselines.md#evaluating-the-implemented-baseline) |
| 2026-11-20 | Chapter 1.2 — candidates, eligibility, and ranking | Lesson introduced | [Shortlist rules and a synthetic worked example](chapters/01-foundations/02-ranking-and-candidates.md) |
| 2026-11-20 | Chapter 1.2 — sort keys for scores and tied movie IDs | Worked example covered | [Tuple comparisons and a custom key](chapters/01-foundations/02-ranking-and-candidates.md#ordering-scores-and-movie-ids) |
| 2026-11-20 | Chapter 1.2 — movie shortlist ranking | Implemented and tested | [Ranking function](src/ranking.py), [eight ranking tests](tests/test_ranking.py) |
| 2026-11-20 | Chapter 1.3 — mean absolute error and baseline comparison | Lesson introduced | [Synthetic worked comparison](chapters/01-foundations/03-comparing-baseline-errors.md) |
| 2026-12-01 | Chapter 1.3 — compare predictors when a film has multiple held-out ratings | Calculated MAE on three ratings | [Observation-level comparison](chapters/01-foundations/03-comparing-baseline-errors.md#counting-held-out-ratings) |
| 2026-12-01 | Chapter 1.3 — reusable mean absolute error | Implemented and tested | [Evaluation helper](src/evaluation.py), [five metric tests](tests/test_evaluation.py) |
| 2026-12-02 | Chapter 1.3 — held-out evaluation | Compared rating error and shortlist outcomes | [Results and coverage](chapters/01-foundations/03-comparing-baseline-errors.md#rating-error-and-shortlist-evaluation) |
| 2026-12-02 | Chapter 2.1 — movie-feature vectors | Lesson introduced | [Feature order and dimension](chapters/02-vectors/01-movie-feature-vectors.md) |
| 2026-12-02 | Chapter 2.1 — Manhattan distance | Implemented and tested on aligned movie vectors | [Distance function](src/similarity.py), [three tests](tests/test_similarity.py) |
| 2026-12-08 | Chapter 2.2 — dot product | Implemented and tested | [Vector operations](src/similarity.py), [tests](tests/test_similarity.py) |
| 2026-12-08 | Chapter 2.2B — weighted Manhattan distance | Implemented and tested | [Distance function](src/similarity.py), [four tests](tests/test_similarity.py) |
| 2026-12-09 | Chapter 2 — viewer weights | Compared two candidate films under two sets of weights | [Worked example](README.md#how-viewer-preferences-change-the-match) |
| 2026-12-09 | Chapter 2.3 — Euclidean norm and normalization | Implemented and tested | [Vector functions](src/similarity.py), [six tests](tests/test_similarity.py) |
| 2026-12-09 | Chapter 2.4 — cosine similarity | Implemented and tested | [Similarity function](src/similarity.py), [five tests](tests/test_similarity.py) |
| 2026-12-18 | Chapter 2.4B — cosine shortlist | Implemented and tested | [Ranking functions](src/ranking.py), [shortlist tests](tests/test_ranking.py) |
| 2026-12-18 | Chapter 2.5 — movie-by-viewer scores | Computed one dot product per movie and viewer | [Scoring function](src/scoring.py), [four tests](tests/test_scoring.py) |
| 2026-12-18 | Chapter 2.6 — single-viewer scoring | Verified NumPy scores against the Python reference and checked empty-catalog shape | [Scoring functions](src/scoring.py), [tests](tests/test_scoring.py) |

Fitting stores per-movie means and an overall mean across individual training ratings. Ranking filters films seen by either viewer, scores eligible candidates with the fitted predictor, and returns up to the requested number of IDs. Tied scores use alphabetical movie ID order. All 54 tests pass with `.venv/bin/python -m unittest discover -s tests -v`.

**Next step.** Review matrix shapes and viewer selection on a fresh catalog.
