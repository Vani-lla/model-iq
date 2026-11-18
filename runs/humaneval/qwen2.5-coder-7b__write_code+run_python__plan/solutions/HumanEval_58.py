def common(l1: list, l2: list):
    # Step 1: Identify the common elements between the two lists
    common_elements = set(l1) & set(l2)

    # Step 2: Remove duplicates (already done by converting to a set)

    # Step 3: Sort the list of unique common elements
    sorted_common_elements = sorted(common_elements)

    # Step 4: Return the sorted list
    return sorted_common_elements
