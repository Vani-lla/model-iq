import collections

def smallest_change(arr):
    # Count the frequency of each element
    freq = collections.Counter(arr)
    # Find the maximum frequency
    max_freq = max(freq.values())
    # Calculate the number of changes needed
    changes_needed = len(arr) - max_freq
    return changes_needed
