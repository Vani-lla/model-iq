def common(l1: list, l2: list):
    common_elements = set(l1) & set(l2)
    return sorted(common_elements)
