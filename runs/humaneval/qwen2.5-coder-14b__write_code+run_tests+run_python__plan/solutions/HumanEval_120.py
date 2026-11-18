def maximum(arr, k):
    # Step 1: Sort the array in descending order
    sorted_arr = sorted(arr, reverse=True)
    
    # Step 2: Select the first k elements from the sorted array
    selected_elements = sorted_arr[:k]
    
    # Step 3: Sort the selected k elements in ascending order
    sorted_selected_elements = sorted(selected_elements)
    
    # Step 4: Return the sorted list of k elements
    return sorted_selected_elements