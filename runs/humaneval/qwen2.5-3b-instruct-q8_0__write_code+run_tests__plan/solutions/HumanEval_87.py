def get_row(lst, x):
    result = []
    for i, row in enumerate(lst):
        for j, val in enumerate(row):
            if val == x:
                result.append((i, len(row) - 1 - j))
    result.sort(key=lambda item: (item[0], -item[1]))
    return result