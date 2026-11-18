def common(l1: list, l2: list):
    # Find common elements
    common_elements = [element for element in l1 if element in l2]

    # Remove duplicates
    unique_common_elements = list(set(common_elements))

    # Sort the common elements
    sorted_common_elements = sorted(unique_common_elements)

    return sorted_common_elements

# Test the function
print(common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121]))
print(common([5, 3, 2, 8], [3, 2]))