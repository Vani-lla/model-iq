def monotonic(l: list):
    diff = [j - i for i, j in zip(l, l[1:])]
    return all(diff == 0) or all(diff > 0) or all(diff < 0)



