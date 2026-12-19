from src.similarity import dot_product


def score_movies(movie_rows, weight_rows):
    """Return a list of score lists, one row per movie and one column per viewer.

    Assume rectangular inputs with matching feature dimensions and a nonempty
    weight matrix. An empty movie catalog should produce an empty list.
    """
    if len(movie_rows) == 0:
        return []

    weights_by_viewer = list(zip(*weight_rows))
    score_result = []
    for movie in movie_rows:
        scores = []
        for viewer_weights in weights_by_viewer:
            scores.append(dot_product(movie, viewer_weights))
        score_result.append(scores)
    return score_result
