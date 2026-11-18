def pluck(arr):
    if not arr:
        return []

    smallest_even = float('inf')
    index = -1

    for i, num in enumerate(arr):
        if num % 2 == 0 and num < smallest_even:
            smallest_even = num
            index = i

    if index == -1:
        return []

    return [smallest_even, index]