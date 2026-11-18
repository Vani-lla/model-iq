def smallest_change(arr):
    if len(arr) < 2:
        return 0
    count = 0
    freq = {}
    for num in arr:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
    odd_count = 0
    for num in freq:
        if freq[num] % 2 != 0:
            odd_count += 1
    return max(0, len(arr) - 2 * odd_count)
