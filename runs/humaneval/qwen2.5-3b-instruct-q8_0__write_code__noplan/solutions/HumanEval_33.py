def sort_third(l: list):
    result = [x for i, x in enumerate(l) if i % 3 != 0]
    sorted_thirds = sorted(l[i] for i in range(2, len(l), 3))
    for i, x in enumerate(sorted_thirds):
        result.insert(3 * i + 2, x)
    return result
