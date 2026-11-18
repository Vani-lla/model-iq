def count_nums(arr):
    def sum_of_digits(n):
        return sum(int(digit) for digit in str(abs(n))) if n != 0 else 0
    return sum(sum_of_digits(num) > 0 for num in arr)
