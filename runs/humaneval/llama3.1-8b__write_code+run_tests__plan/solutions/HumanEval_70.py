def strange_sort_list(lst):
    if not lst:
        return []
    sorted_lst = sorted(lst)
    result = []
    i = 0
    while len(result) < len(lst):
        result.append(sorted_lst[i])
        i += 1
        if i < len(sorted_lst):
            result.append(sorted_lst[-i])
        else:
            break
    return result