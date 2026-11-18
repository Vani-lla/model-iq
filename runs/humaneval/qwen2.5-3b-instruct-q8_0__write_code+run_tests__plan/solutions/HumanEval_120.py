def maximum(arr, k):
    # Initialize an empty list to store the maximum k numbers.
    max_k_numbers = []

    # Sort the array in descending order.
    sorted_arr = sorted(arr, reverse=True)

    # Take the first k elements from the sorted array.
    max_k_numbers = sorted_arr[:k]

    # Return the list of the first k elements.
    return max_k_numbers
