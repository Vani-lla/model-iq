import numpy as np

def prod_signs(arr):
    if not arr:
        return None
    signs = 1
    magnitudes = 0
    for num in arr:
        if num != 0:
            signs *= np.sign(num)
        magnitudes += abs(num)
    return signs * magnitudes