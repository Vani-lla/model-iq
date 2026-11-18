def add_elements(arr, k):
    result = 0
    for i, num in enumerate(arr[:k]):
        if num >= 10 and num < 100:
            result += num
    return result