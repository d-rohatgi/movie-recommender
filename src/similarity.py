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
