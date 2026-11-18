def sort_array(array):
    # Calculate the sum of the first and last elements of the array.
    first_last_sum = array[0] + array[-1]

    # Check if the sum is odd or even.
    if first_last_sum % 2 == 0:
        # If the sum is even, sort the array in descending order.
        sorted_array = sorted(array, reverse=True)
    else:
        # If the sum is odd, sort the array in ascending order.
        sorted_array = sorted(array)

    # Return a copy of the sorted array.
    return sorted_array