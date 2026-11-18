import collections

def smallest_change(arr):
    freq = collections.Counter(arr)
    max_freq = max(freq.values())
    changes_needed = len(arr) - max_freq
    if changes_needed == 0:
        return 0
    else:
        return changes_needed