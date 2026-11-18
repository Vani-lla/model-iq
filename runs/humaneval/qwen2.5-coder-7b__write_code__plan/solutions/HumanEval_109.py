def move_one_ball(arr):
    if not arr:
        return True

    break_point = None
    for i in range(1, len(arr)):
        if arr[i] < arr[i - 1]:
            if break_point is not None:
                return False
            break_point = i

    if break_point is None:
        return True

    return arr[break_point:] + arr[:break_point] == sorted(arr[break_point:]) + sorted(arr[:break_point])
