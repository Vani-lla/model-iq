def count_nums(arr):
    counter = 0
    for num in arr:
        if num > 0:
            sum_digits = sum(int(digit) for digit in str(num))
        else:
            sum_digits = sum(int(digit) for digit in str(num)[1:])
        if sum_digits > 0:
            counter += 1
    return counter