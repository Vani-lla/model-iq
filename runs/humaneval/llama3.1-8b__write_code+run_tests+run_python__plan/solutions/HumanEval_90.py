import heapq

def next_smallest(lst):
    if not lst:
        return None
    lst = list(set(lst))
    if len(lst) < 2:
        return None
    return heapq.nsmallest(2, lst)[1]
