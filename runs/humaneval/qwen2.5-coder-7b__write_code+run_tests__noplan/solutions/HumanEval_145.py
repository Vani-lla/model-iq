import functools


def order_by_points(nums):
    def digit_sum(n):
        return sum(int(digit) for digit in str(abs(n)))

    return sorted(nums, key=functools.cmp_to_key(lambda x, y: (digit_sum(x) - digit_sum(y), nums.index(x) - nums.index(y))))
