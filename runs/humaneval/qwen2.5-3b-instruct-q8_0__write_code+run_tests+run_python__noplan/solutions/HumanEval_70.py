def strange_sort_list(lst):
    if not lst:
        return []
    sorted_lst = sorted(lst)
    result = []
    while sorted_lst:
        result.append(min(sorted_lst))
        sorted_lst.remove(min(sorted_lst))
        if sorted_lst:
            result.append(max(sorted_lst))
            sorted_lst.remove(max(sorted_lst))
    return result