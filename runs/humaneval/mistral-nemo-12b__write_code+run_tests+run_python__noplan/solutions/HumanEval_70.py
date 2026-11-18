def strange_sort_list(lst):
    
    sorted_list = sorted(lst)
    result = []
    while sorted_list:
        result.append(sorted_list.pop(0))
        if sorted_list:
            result.append(sorted_list.pop(-1))
    return result
