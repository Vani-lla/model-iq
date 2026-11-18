def next_smallest(lst):
    if len(lst) < 2:
        return None
    unique_lst = sorted(set(lst))
    return unique_lst[1] if len(unique_lst) > 1 else None