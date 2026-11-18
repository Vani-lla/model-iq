import itertools

def next_smallest(lst):
    if not lst:
        return None
    unique_lst = list(set(lst))
    unique_lst.sort()
    if len(unique_lst) < 2:
        return None
    return unique_lst[1]
