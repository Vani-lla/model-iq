def smallest_change(arr):
    if len(arr) < 2:
        return 0
    arr.sort()
    i, j = 0, len(arr) - 1
    changes = 0
    while i < j:
        if arr[i] == arr[j]:
            i += 1
            j -= 1
        else:
            changes += 1
            i += 1
    return changes