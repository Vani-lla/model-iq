def search(lst):
    freq = {}
    for num in lst:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
    result = -1
    for num in sorted(freq.keys()):
        if freq[num] >= num and (result == -1 or num > result):
            result = num
    return result