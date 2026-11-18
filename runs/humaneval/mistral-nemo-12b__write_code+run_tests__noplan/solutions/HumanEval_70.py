def strange_sort_list(lst):
    
    strange_list = []
    while lst:
        strange_list.append(min(lst))
        lst.remove(min(lst))
        if lst:
            strange_list.append(max(lst))
            lst.remove(max(lst))
    return strange_list
