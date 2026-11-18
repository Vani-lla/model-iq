def add_elements(arr, k):
    # Filter elements with at most two digits from the first k elements
    filtered_elements = [x for x in arr[:k] if -99 <= x <= 99]

    # Sum up the filtered elements
    return sum(filtered_elements)
