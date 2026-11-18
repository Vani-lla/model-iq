def add_elements(arr, k):
    
    sum = 0
    for i in range(k):
        if 0 <= arr[i] <= 99:
            sum += arr[i]
    
    return sum
