def add_elements(arr, k):
    
    sum_of_elements = 0
    for i in range(k):
        if 0 <= arr[i] <= 99:
            sum_of_elements += arr[i]
    
    return sum_of_elements