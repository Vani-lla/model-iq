def maximum(arr, k):
    # Sort the array in descending order
    sorted_arr = sorted(arr, reverse=True)
    # Select the first k elements from the sorted array
    result = sorted_arr[:k]
    # Return the selected elements as a sorted list
    return sorted(result)