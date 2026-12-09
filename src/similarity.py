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
