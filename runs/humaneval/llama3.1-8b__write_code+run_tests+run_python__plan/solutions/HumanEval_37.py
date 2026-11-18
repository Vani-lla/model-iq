def sort_even(l: list):
    odd = [x for i, x in enumerate(l) if i % 2 != 0]
    even = [x for i, x in enumerate(l) if i % 2 == 0]
    even.sort()
    return odd + even