def sort_even(l: list):
    even = sorted(l[::2])
    return [l[i] if i % 2 == 0 else even.pop(0) for i in range(len(l))]
