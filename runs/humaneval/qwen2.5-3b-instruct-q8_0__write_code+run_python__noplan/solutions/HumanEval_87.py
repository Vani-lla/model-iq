def get_row(lst, x):
    result = []
    for y, row in enumerate(lst):
        for i, num in enumerate(row):
            if num == x:
                result.append((y, len(row) - 1 - i))
    result.sort(key=lambda coord: (coord[0], -coord[1]))
    return result