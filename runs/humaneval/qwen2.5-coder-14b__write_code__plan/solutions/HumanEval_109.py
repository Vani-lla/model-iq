def move_one_ball(arr):
    if not arr:
        return True
    n = len(arr)
    inversion_count = 0
    inversion_index = -1
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            inversion_count += 1
            inversion_index = i
    if inversion_count == 0:
        return True
    elif inversion_count == 1:
        return arr[inversion_index] <= arr[(inversion_index + 2) % n]
    else:
        return False