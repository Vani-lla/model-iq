def prod_signs(arr):
    if not arr:
        return None
    signs_product = 1
    for num in arr:
        if num < 0:
            signs_product *= -1
        elif num > 0:
            signs_product *= 1
    magnitude_sum = sum(abs(num) for num in arr)
    return magnitude_sum * signs_product