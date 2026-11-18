def pluck(arr):
    smallest_even = float('inf')
    result = None
    for i, num in enumerate(arr):
        if num % 2 == 0:
            if num < smallest_even:
                smallest_even = num
                result = [num, i]
            elif num == smallest_even and i < result[1]:
                result = [num, i]
    return result if result is not None else []