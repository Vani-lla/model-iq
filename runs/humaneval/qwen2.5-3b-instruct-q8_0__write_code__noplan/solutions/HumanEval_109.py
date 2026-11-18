def move_one_ball(arr):
    if not arr:
        return True
    arr_len = len(arr)
    for i in range(arr_len):
        if all(arr[i] <= arr[(i + 1) % arr_len]):
            return True
    return False