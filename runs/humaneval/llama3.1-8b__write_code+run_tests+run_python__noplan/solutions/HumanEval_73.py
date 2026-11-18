def smallest_change(arr):
    count = 0
    freq = {}
    for num in arr:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
    odd_count = 0
    for key in freq:
        if freq[key] % 2 != 0:
            odd_count += 1
    return len(arr) - max(0, odd_count - 1)