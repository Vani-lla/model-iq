def sort_even(l: list):
    even = sorted(l[::2])
    return [y if i % 2 == 0 else x for i, x in enumerate(l)]