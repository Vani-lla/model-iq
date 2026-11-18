import itertools

def move_one_ball(arr):
    if not arr:
        return True
    sorted_arr = sorted(arr)
    for i in range(len(arr)):
        if arr == sorted_arr[i:] + sorted_arr[:i]:
            return True
    return False