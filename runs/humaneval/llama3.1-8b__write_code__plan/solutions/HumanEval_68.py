def pluck(arr):
    if not arr:
        return []
    even_values = [x for x in arr if x % 2 == 0]
    smallest_even_value = min(even_values) if even_values else float('inf')
    smallest_even_value_index = min((x for x in arr if x == smallest_even_value), key=arr.index)
    return [smallest_even_value, smallest_even_value_index]