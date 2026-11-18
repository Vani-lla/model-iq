def count_nums(arr):
    def sum_of_digits(n):
        if n < 0:
            return -1 + sum(int(digit) for digit in str(abs(n))[1:]).
        else:
            return sum(int(digit) for digit in str(n))
    return sum(1 for num in arr if sum_of_digits(num) > 0)