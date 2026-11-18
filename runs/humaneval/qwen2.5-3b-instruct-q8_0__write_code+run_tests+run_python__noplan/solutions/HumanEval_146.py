def specialFilter(nums):
    def is_odd_digit(n):
        return n % 2 != 0

    def has_odd_first_last(nums):
        count = 0
        for num in nums:
            num_str = str(abs(num))
            if int(num_str[0]) % 2 != 0 and int(num_str[-1]) % 2 != 0:
                count += 1
        return count

    filtered_nums = [num for num in nums if num > 10 and has_odd_first_last([num])]
    return len(filtered_nums)
