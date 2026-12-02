def mean_absolute_error(actual_ratings, predictions):
    """Return MAE for two equally long, nonempty sequences, or raise ValueError."""
    res = []
    if len(predictions) == 0 or len(actual_ratings) == 0:
        raise ValueError("no predictions or actual_ratings")
    if len(actual_ratings) != len(predictions):
        raise ValueError("predictions != actual ratings")
    for actual_rating, prediction in zip(actual_ratings, predictions):
        res.append(abs(actual_rating-prediction))
    return sum(res)/len(predictions)

