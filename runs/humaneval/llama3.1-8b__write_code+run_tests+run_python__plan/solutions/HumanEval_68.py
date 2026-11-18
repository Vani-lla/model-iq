def pluck(arr):
    if not arr:
        return []
    even_values = [x for x in arr if x % 2 == 0]
    smallest_even = min(even_values) if even_values else float('inf')
    smallest_index = min([i for i, x in enumerate(arr) if x == smallest_even])
    return [smallest_even, smallest_index]