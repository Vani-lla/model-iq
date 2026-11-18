def sum_of_digits(n):
    if n < 0:
        return -1 * sum(int(digit) for digit in str(n) if digit != '-')
    else:
        return sum(int(digit) for digit in str(n))

def count_nums(arr):
    count = 0
    for num in arr:
        if sum_of_digits(num) > 0:
            count += 1
    return count

# Test cases
assert count_nums([]) == 0
assert count_nums([-1, 11, -11]) == 1
assert count_nums([1, 1, 2]) == 3