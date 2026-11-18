import itertools

def sort_even(l: list):
    odd = [x for i, x in enumerate(l) if i % 2 == 0]
    even = sorted([x for i, x in enumerate(l) if i % 2 != 0])
    return odd + even