def specialFilter(nums):
    def is_odd_and_greater_than_10(num):
        if num <= 10:
            return False
        num_str = str(abs(num))  # Convert to string and take absolute value
        return int(num_str[0]) % 2 != 0 and int(num_str[-1]) % 2 != 0

    return sum(is_odd_and_greater_than_10(num) for num in nums)
