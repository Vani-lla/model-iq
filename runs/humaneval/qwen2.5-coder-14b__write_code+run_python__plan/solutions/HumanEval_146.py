def specialFilter(nums):
    count = 0
    for num in nums:
        if num > 10:
            num_str = str(num)
            if num_str[0] in '13579' and num_str[-1] in '13579':
                count += 1
    return count