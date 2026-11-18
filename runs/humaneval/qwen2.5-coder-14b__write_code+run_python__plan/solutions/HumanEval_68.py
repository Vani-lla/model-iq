def pluck(arr):
    if not arr:
        return []
    
    smallest_even_value = float('inf')
    smallest_even_index = -1
    
    for index, value in enumerate(arr):
        if value % 2 == 0 and value < smallest_even_value:
            smallest_even_value = value
            smallest_even_index = index
    
    if smallest_even_index == -1:
        return []
    else:
        return [smallest_even_value, smallest_even_index]