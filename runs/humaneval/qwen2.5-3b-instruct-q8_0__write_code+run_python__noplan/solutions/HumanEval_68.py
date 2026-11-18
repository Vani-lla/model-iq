def pluck(arr):
    if not arr:
        return []
    even_values = [node for node in arr if node % 2 == 0]
    if not even_values:
        return []
    min_even = min(even_values)
    min_index = even_values.index(min_even)
    return [min_even, min_index]