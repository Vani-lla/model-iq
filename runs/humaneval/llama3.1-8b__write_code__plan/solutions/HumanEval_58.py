import numpy as np

def common(l1: list, l2: list):
    # Find common elements
    common_elements = [value for value in l1 if value in l2]

    # Remove duplicates and sort the list
    common_elements = sorted(set(common_elements))

    return common_elements

# Test the function
print(common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]))
print(common([5, 3, 2, 8], [3, 2]))