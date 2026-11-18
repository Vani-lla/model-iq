def add_elements(arr, k):
    # Initialize a variable to store the sum of elements with at most two digits.
    total_sum = 0

    # Iterate through the first k elements of the array.
    for i in range(k):
        # For each element, check if it has at most two digits.
        if len(str(arr[i])) <= 2:
            # If it does, add it to the sum.
            total_sum += arr[i]

    # Return the sum.
    return total_sum