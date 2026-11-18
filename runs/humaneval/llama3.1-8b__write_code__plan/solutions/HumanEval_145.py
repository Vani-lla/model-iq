import operator

def order_by_points(nums):
    def sum_of_digits(n):
        return sum(int(digit) for digit in str(abs(n)))

    return sorted((n, i) for i, n in enumerate(nums))
    
    key = lambda x: (sum_of_digits(x[0]), x[1])
    return [n for n, i in sorted(nums, key=key)]