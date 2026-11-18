import sys

def minSubArraySum(nums):
    min_sum = sys.maxsize
    cum_sum = 0
    for num in nums:
        cum_sum += num
        min_sum = min(min_sum, cum_sum)
        if cum_sum > 0:
            min_sum = min(min_sum, cum_sum)
    return min_sum
