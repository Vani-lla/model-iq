def pluck(arr):
    evens = [(i, val) for i, val in enumerate(arr) if val % 2 == 0]
    if evens:
        return min(evens, key=lambda x: (x[1], x[0]))
    return []