import numpy as np

def by_length(arr):
    # Filter the array
    filtered_arr = [num for num in arr if 1 <= num <= 9]

    # Sort the filtered array
    filtered_arr.sort()

    # Reverse the sorted array
    filtered_arr.reverse()

    # Replace digits with their names
    digit_names = {1: 'One', 2: 'Two', 3: 'Three', 4: 'Four', 5: 'Five', 6: 'Six', 7: 'Seven', 8: 'Eight', 9: 'Nine'}
    result = [digit_names[num] for num in filtered_arr]

    return result