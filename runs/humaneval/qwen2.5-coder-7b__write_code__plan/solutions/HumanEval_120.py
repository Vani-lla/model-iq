def maximum(arr, k):
    # Step 1: Sort the array
    arr.sort()
    # Step 2: Select the last k elements
    result = arr[-k:]
    # Step 3: Return the result
    return result