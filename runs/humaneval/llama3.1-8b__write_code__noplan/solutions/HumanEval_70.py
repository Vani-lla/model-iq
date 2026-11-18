def strange_sort_list(lst):
    if not lst:
        return []
    sorted_lst = sorted(lst)
    result = [sorted_lst[0]]
    for i in range(1, len(sorted_lst), 2):
        result.append(sorted_lst[i])
        if i + 1 < len(sorted_lst):
            result.append(sorted_lst[i + 1])
    return result