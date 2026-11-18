def strange_sort_list(lst):
    if not lst:
        return lst
    sorted_list = []
    while lst:
        min_val = min(lst)
        sorted_list.append(min_val)
        lst.remove(min_val)
        if lst:
            max_val = max(lst)
            sorted_list.append(max_val)
            lst.remove(max_val)
    return sorted_list