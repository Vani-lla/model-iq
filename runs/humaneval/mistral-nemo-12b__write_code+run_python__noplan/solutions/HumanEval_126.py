def is_sorted(lst):
    return all(x < y for x, y in zip(lst, lst[1:]))
