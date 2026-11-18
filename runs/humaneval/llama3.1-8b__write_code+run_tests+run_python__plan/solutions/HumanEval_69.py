def search(lst):
    freq = {}
    for num in lst:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
    for num in sorted(freq, reverse=True):
        if freq[num] >= num:
            return num
    return -1