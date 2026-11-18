def next_smallest(lst):
    if len(lst) < 2:
        return None
    lst = sorted(set(lst))
    return lst[1]