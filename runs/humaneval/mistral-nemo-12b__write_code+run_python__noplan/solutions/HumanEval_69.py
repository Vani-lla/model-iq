def search(lst):
    freq = {i: lst.count(i) for i in lst}
    return max([i for i in freq if freq[i] >= i] or [-1])
