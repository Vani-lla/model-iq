import operator

def order_by_points(nums):
    def sum_of_digits(n):
        return sum(int(digit) for digit in str(abs(n)))

    return sorted((n, i) for i, n in enumerate(nums), key=operator.itemgetter(1))
