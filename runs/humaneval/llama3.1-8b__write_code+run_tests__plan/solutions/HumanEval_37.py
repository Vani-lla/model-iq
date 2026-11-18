def sort_even(l: list):
    odd = [l[i] for i in range(len(l)) if i % 2 != 0]
    even = [l[i] for i in range(len(l)) if i % 2 == 0]
    even.sort()
    return odd + even