def get_row(lst, x):
    result = []
    for i, row in enumerate(lst):
        if x in row:
            result.extend([(i, j) for j in reversed(row).index(x)])
    return sorted(result, key=lambda x: (x[0], -x[1]))