def common(l1: list, l2: list):
    # Find common elements
    common_elements = [element for element in l1 if element in l2]

    # Remove duplicates and sort the list
    return sorted(set(common_elements))
