def strange_sort_list(lst):
    
    sorted_list = sorted(lst)
    result = []
    while sorted_list:
        result.append(sorted_list[0])
        sorted_list.remove(sorted_list[0])
        if sorted_list:
            result.append(sorted_list[-1])
            sorted_list.remove(sorted_list[-1])
    return result
