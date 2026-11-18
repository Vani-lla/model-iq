def add_elements(arr, k):
    # Filter elements with at most two digits from the first k elements
    filtered_elements = [x for x in arr[:k] if 0 <= x <= 99]

    # Sum the filtered elements
    result = sum(filtered_elements)

    # Return the result
    return result
