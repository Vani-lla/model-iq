def specialFilter(nums):
    def is_odd_first_last(num):
        return num > 0 and num % 10 != 0 and num // 10 % 10 != 0

    return sum(1 for num in nums if num > 10 and is_odd_first_last(num))