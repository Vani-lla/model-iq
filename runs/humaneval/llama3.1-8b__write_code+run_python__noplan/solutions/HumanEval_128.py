def prod_signs(arr):
    if not arr:
        return None
    signs = 1
    for num in arr:
        if num < 0:
            signs *= -1
        elif num > 0:
            signs *= 1
    return sum(abs(num) * signs for num in arr)