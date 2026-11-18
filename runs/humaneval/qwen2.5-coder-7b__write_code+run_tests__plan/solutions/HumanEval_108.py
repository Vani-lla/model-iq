def count_nums(arr):
    count = 0
    for num in arr:
        if num >= 0:
            digit_sum = sum(int(digit) for digit in str(num))
        else:
            digits = [int(d) for d in str(num)[1:]]
            digits[0] = -digits[0]
            digit_sum = sum(digits)
        if digit_sum > 0:
            count += 1
    return count
