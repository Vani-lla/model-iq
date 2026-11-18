def add_elements(arr, k):
    sum_two_digit = 0
    for i in range(k):
        if len(str(arr[i])) <= 2:
            sum_two_digit += arr[i]
    return sum_two_digit