def specialFilter(nums):
    def is_odd_first_last(num):
        return num > 9 and num < 10 and (num % 10) % 2 != 0 and (num // 10) % 2 != 0

    return sum(1 for num in nums if num > 10 and is_odd_first_last(num))