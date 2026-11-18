def get_row(lst, x):
    result = []
    for i, row in enumerate(lst):
        if x in row:
            result.extend(list(zip([i]*len(row), reversed(range(len(row))))))
    result.sort(key=lambda x: (x[0], -x[1]))
    return result
