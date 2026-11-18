def specialFilter(nums):
    def is_odd_and_greater_than_10(num):
        if num <= 10:
            return False
        num_str = str(abs(num))
        return int(num_str[0]) % 2 == 1 and int(num_str[-1]) % 2 == 1

    return sum(is_odd_and_greater_than_10(num) for num in nums)
