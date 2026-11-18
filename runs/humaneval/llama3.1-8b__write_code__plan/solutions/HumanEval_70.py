import heapq

def strange_sort_list(lst):
    if not lst:
        return []
    sorted_lst = lst.copy()
    heapq.heapify(sorted_lst)
    result = []
    while sorted_lst:
        result.append(heapq.heappop(sorted_lst))
        if sorted_lst:
            result.append(heapq.heappop(sorted_lst))
    return result
