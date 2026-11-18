def search(lst):
    freq_dict = {}
    for num in lst:
        if num in freq_dict:
            freq_dict[num] += 1
        else:
            freq_dict[num] = 1
    sorted_lst = sorted(lst, reverse=True)
    for num in sorted_lst:
        if freq_dict[num] >= num:
            return num
    return -1