# Movie Recommender

A Python project for two people choosing a movie together. The current recommender filters out films either viewer has seen and ranks the remaining titles by average rating. The goal is a shared shortlist that reflects both viewers’ tastes.

## Try the shortlist

From the repository root, start `python3` and paste this example. It uses synthetic ratings and the Python standard library.

```python
from src.baseline import fit_movie_mean
from src.ranking import recommend_movies

# Each row holds (viewer_id, movie_id, rating).
ratings = [("a", "X", 5), ("b", "X", 3), ("a", "Y", 1)]
model = fit_movie_mean(ratings)

shortlist = recommend_movies(
    model,
    candidates=["X", "Y", "Z"],
    seen_by_you={"X"},
    seen_by_partner=set(),
    k=2,
)
print(shortlist)  # ['Z', 'Y']
```

X has the highest average, but one viewer has already seen it. Z has no ratings, so it gets the mean of all three training ratings, 3. That puts Z ahead of Y, which scored 1. Ties go in alphabetical order by movie ID.

## How viewer preferences change the match

The [similarity functions](src/similarity.py) compare films by their features. The shortlist above still uses the [rating baseline](src/baseline.py). This separate example shows how two viewers can start with the same favorite and disagree about the closest match.

Each tuple records **(action, comedy)** on a synthetic 0–5 scale. A larger weight makes a mismatch on that feature more costly. A smaller weighted Manhattan distance means a closer match.

```python
from src.similarity import weighted_manhattan_distance

favorite = (4, 3)
films = {"A": (4, 1), "B": (2, 3)}

for weights in [(3, 1), (1, 3)]:
    distances = {
        film: weighted_manhattan_distance(favorite, features, weights)
        for film, features in films.items()
    }
    print(weights, distances)
```

| Viewer weights | Distance to A | Distance to B | Closest match |
| --- | ---: | ---: | --- |
| Action 3, comedy 1 | 2 | 6 | A |
| Action 1, comedy 3 | 6 | 2 | B |

A matches the favorite’s action level. B matches its comedy level. The weights here are chosen by hand.

## Evaluation and tests

The [evaluation helper](src/evaluation.py) measures mean absolute error (MAE) in rating points. To compare predictors, fit them on the same training data and score them on the same held-out ratings. Two predictors can have identical MAE and put different films first, so we also examine which film tops the shortlist.

The vectorized scoring tests use NumPy. From the repository root, set up the environment and run the suite.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest discover -s tests -v
```

## Project notes

- [Observations, predictions, and baselines](chapters/01-foundations/01-observations-and-baselines.md)
- [From scores to a shortlist](chapters/01-foundations/02-ranking-and-candidates.md)
- [Comparing baseline prediction errors](chapters/01-foundations/03-comparing-baseline-errors.md)
- [Movie-feature vectors](chapters/02-vectors/01-movie-feature-vectors.md)
- [Progress log](PROGRESS.md)
