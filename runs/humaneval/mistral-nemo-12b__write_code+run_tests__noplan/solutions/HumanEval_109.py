def move_one_ball(arr):
    sorted_arr = sorted(arr)
    for _ in range(len(arr)):
        if arr == sorted_arr:
            return True
        arr.append(arr.pop(0))
    return False