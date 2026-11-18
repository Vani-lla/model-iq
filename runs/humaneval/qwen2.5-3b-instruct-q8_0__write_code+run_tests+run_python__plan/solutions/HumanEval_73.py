def smallest_change(arr):
    if arr == arr[::-1]:
        return 0
    min_changes = 0
    left, right = 0, len(arr) - 1

    while left < right:
        if arr[left] != arr[right]:
            min_changes += 1
        left += 1
        right -= 1

    return min_changes