import functools


def order_by_points(nums):
    def sum_of_digits(n):
        return sum(int(digit) for digit in str(abs(n)))

    return sorted(nums, key=functools.cmp_to_key(lambda x, y: (sum_of_digits(x) - sum_of_digits(y), nums.index(x) - nums.index(y))))
