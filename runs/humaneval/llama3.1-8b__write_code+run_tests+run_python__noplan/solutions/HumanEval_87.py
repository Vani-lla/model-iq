def get_row(lst, x):
    return [(i, j) for i, row in enumerate(lst) for j, val in enumerate(row) if val == x]
