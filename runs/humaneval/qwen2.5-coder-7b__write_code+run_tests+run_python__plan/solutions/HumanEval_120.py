def maximum(arr, k):
    # Step 1: Sort the array in descending order
    sorted_arr = sorted(arr, reverse=True)

    # Step 2: Select the first k elements from the sorted array
    selected_elements = sorted_arr[:k]

    # Step 3: Return the selected elements as a sorted list
    return sorted(selected_elements)
