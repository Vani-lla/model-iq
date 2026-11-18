def minSubArraySum(nums):
    min_sum = float('inf')
    cum_sum = 0
    for num in nums:
        cum_sum += num
        min_sum = min(min_sum, cum_sum)
    return min_sum