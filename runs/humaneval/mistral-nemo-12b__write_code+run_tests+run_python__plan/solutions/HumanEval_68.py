def pluck(arr):
    min_even = None
    min_index = None
    for i, value in enumerate(arr):
        if value % 2 == 0:
            if min_even is None or value < min_even:
                min_even = value
                min_index = i
            elif value == min_even and i < min_index:
                min_index = i
    return [] if min_even is None else [min_even, min_index]
