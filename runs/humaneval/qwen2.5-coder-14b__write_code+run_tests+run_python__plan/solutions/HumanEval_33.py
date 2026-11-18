def sort_third(l: list):
    indices = [i for i in range(len(l)) if i % 3 == 0]
    values = [l[i] for i in indices]
    values.sort()
    result = l.copy()
    for idx, value in zip(indices, values):
        result[idx] = value
    return result