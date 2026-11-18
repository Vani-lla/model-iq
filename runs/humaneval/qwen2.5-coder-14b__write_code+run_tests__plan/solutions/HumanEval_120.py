def maximum(arr, k):
    sorted_arr = sorted(arr, reverse=True)
    max_k_elements = sorted_arr[:k]
    return sorted(max_k_elements)