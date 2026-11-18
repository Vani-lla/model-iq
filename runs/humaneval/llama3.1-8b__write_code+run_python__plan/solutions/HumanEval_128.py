def prod_signs(arr):
    if not arr:
        return None
    signs_product = 1
    magnitude_sum = 0
    for num in arr:
        if num == 0:
            return 0
        signs_product *= 1 if num > 0 else -1
        magnitude_sum += abs(num)
    return magnitude_sum * signs_product