def move_one_ball(arr):
    if not arr:
        return True

    n = len(arr)
    index = -1

    for i in range(1, n):
        if arr[i] < arr[i - 1]:
            if index != -1:
                return False
            index = i

    if index == -1:
        return True

    if arr[-1] <= arr[0] and index == n - 1:
        return True

    return False
