def minSubArraySum(nums):
    n = len(nums)
    min_sum = nums[0]
    for i in range(n):
        current_sum = 0
        for j in range(i, n):
            current_sum += nums[j]
            min_sum = min(min_sum, current_sum)
    return min_sum