def search(lst):
    freq = {}
    for num in lst:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
    sorted_lst = sorted(lst, reverse=True)
    for num in sorted_lst:
        if freq[num] >= num:
            return num
    return -1