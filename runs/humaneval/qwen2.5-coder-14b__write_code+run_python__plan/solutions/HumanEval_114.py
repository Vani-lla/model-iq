def minSubArraySum(nums):
    current_min = float('inf')
    overall_min = float('inf')
    for num in nums:
        current_min = min(num, current_min + num)
        overall_min = min(overall_min, current_min)
    return overall_min