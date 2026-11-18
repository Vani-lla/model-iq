def add_elements(arr, k):
    total_sum = 0
    for i in range(k):
        if -100 < arr[i] < 100:
            total_sum += arr[i]
    return total_sum