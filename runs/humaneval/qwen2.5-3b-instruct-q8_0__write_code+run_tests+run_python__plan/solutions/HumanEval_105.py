def by_length(arr):
    # Filter out any numbers from the array that are not between 1 and 9.
    filtered_arr = [num for num in arr if 1 <= num <= 9]

    # Sort the remaining numbers in ascending order.
    sorted_arr = sorted(filtered_arr)

    # Reverse the sorted array.
    reversed_arr = sorted_arr[::-1]

    # Create a mapping from numbers 1 to 9 to their corresponding names.
    name_map = {1: 'One', 2: 'Two', 3: 'Three', 4: 'Four', 5: 'Five', 6: 'Six', 7: 'Seven', 8: 'Eight', 9: 'Nine'}

    # Replace each number in the reversed array with its name using the mapping.
    result = [name_map[num] for num in reversed_arr]

    # Return the resulting array.
    return result