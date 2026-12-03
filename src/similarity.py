def manhattan_distance(first, second):
    """Return the total absolute difference for two aligned, equal-length vectors."""
    sum = 0
    for x, y in zip(first, second):
        sum += abs(x-y)
    return sum
