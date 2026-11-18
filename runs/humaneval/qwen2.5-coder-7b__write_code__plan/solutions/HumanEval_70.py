def strange_sort_list(lst):
    result = []
    lst.sort()
    start = 0
    end = len(lst) - 1
    while start <= end:
        if start == end:
            result.append(lst[start])
        else:
            result.append(lst[start])
            result.append(lst[end])
        start += 1
        end -= 1
    return result