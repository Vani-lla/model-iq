def search(lst):
    freq = {i: lst.count(i) for i in lst}
    return max([i for i in freq if freq[i] >= i]) if len([i for i in freq if freq[i] >= i]) > 0 else -1
