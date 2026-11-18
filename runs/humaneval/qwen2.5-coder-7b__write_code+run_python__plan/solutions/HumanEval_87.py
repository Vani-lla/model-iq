def get_row(lst, x):
    result = []
    for row_idx, row in enumerate(lst):
        for col_idx, value in enumerate(row):
            if value == x:
                result.append((row_idx, col_idx))
    result.sort(key=lambda x: (x[0], -x[1]))
    return result
