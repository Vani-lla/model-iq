def next_smallest(lst):
    if len(lst) < 2:
        return None
    unique_elements = sorted(set(lst))
    return unique_elements[1] if len(unique_elements) > 1 else None