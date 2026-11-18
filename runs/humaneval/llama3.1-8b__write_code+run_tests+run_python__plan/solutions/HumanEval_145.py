def order_by_points(nums):
    if not nums:
        return []
    return sorted(((num, i) for i, num in enumerate(nums)), key=lambda x: (sum(int(digit) for digit in str(abs(x[0]))), x[1]))
