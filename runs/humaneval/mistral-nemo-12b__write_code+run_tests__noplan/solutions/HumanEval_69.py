def search(lst):
    freq = {i: lst.count(i) for i in lst}
    return max([k for k, v in freq.items() if v >= k] or [-1])
