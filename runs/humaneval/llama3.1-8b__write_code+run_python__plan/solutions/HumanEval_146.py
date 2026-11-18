def specialFilter(nums):
    def is_odd_first_last(num):
        return num > 10 and num % 10 != 0 and num // 10 % 10 != 0
    return sum(1 for num in nums if is_odd_first_last(num))