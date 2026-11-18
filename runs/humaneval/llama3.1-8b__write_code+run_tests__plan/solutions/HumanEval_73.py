import collections

def smallest_change(arr):
    freq = collections.Counter(arr)
    max_freq = max(freq.values())
    return len(arr) - max_freq
