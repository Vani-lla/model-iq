def search(lst):
    freq = {}
    for num in lst:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
    result = -1
    for num in sorted(freq.keys(), reverse=True):
        if freq[num] >= num and freq[num] >= result:
            result = freq[num]
            if result >= num:
                return num
    return result