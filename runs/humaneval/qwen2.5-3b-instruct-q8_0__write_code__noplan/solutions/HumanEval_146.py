def specialFilter(nums):
    def is_odd_digit(n):
        return n % 2 != 0

    def has_odd_ends(num):
        return is_odd_digit(abs(num % 10)) and is_odd_digit(abs(num // 10))

    count = 0
    for num in nums:
        if num > 10 and has_odd_ends(num):
            count += 1
    return count