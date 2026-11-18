def count_nums(arr):
    counter = 0
    for num in arr:
        if num > 0:
            digit_sum = sum(int(digit) for digit in str(num))
        else:
            digit_sum = int(str(num)[1:]) - 1
        if digit_sum > 0:
            counter += 1
    return counter