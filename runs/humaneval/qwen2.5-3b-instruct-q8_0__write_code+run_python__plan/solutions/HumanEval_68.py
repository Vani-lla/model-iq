def pluck(arr):
    result = []
    for i, value in enumerate(arr):
        if value % 2 == 0:
            if not result or value < result[0] or (value == result[0] and i < result[1]):
                result = [value, i]
    return result if result else []