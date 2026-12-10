from math import sqrt


def manhattan_distance(first, second):
    """Return the total absolute difference for two aligned, equal-length vectors."""
    sum = 0
    for x, y in zip(first, second):
        sum += abs(x-y)
    return sum


def dot_product(first, second):
    """Return the dot product of two numeric tuples. Raise ValueError for unequal lengths."""
    if len(first) != len(second):
        raise ValueError("not equal length")
    res = 0
    for f, s in zip(first, second):
        res += f * s
    return res


def weighted_manhattan_distance(first, second, weights):
    """Use nonnegative weights. Raise ValueError if the tuple lengths differ."""
    if len(first) != len(second) or len(first) != len(weights):
        raise ValueError("not equal lengths")
    absolute_diff = tuple(abs(a - b) for a, b in zip(first, second))
    dot_result = dot_product(absolute_diff, weights)
    return dot_result


def euclidean_norm(vector):
    """Return the Euclidean length of a numeric tuple."""
    res_sum = dot_product(vector, vector)
    return sqrt(res_sum)


def normalize(vector):
    """Return a unit tuple in the same direction. Raise ValueError for zero length."""
    eu_norm = euclidean_norm(vector)
    if eu_norm == 0:
        raise ValueError("zero length")
    return tuple(v / eu_norm for v in vector)


def cosine_similarity(first, second):
    """Compare two nonzero numeric tuples of equal dimension."""
    return dot_product(normalize(first), normalize(second))
