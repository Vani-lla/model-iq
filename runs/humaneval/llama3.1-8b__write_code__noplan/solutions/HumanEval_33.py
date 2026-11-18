def sort_third(l: list):
    return [x if i % 3 != 0 else sorted([x for i, x in enumerate(l) if i % 3 == 0])[j] for j, i in enumerate([x for x in range(len(l)) if x % 3 == 0])]