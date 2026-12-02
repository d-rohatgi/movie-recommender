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

Fitting stores per-movie means and an overall mean across individual training ratings. Ranking filters films seen by either viewer, scores eligible candidates with the fitted predictor, and returns up to the requested number of IDs. Tied scores use alphabetical movie ID order. All eighteen tests pass with `python3 -m unittest discover -s tests -v`.

**Next step.** Use the evaluation helper to score both baselines on the same held-out rows.
