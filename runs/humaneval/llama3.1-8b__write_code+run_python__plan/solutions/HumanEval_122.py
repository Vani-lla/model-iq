def add_elements(arr, k):
    # Filter the array
    filtered_arr = [num for num in arr[:k] if num <= 99 or 100 <= num <= 999]

    # Calculate the sum
    total = sum(filtered_arr)

    # Return the sum
    return total