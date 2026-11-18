def get_row(lst, x):
    result = []
    for i, row in enumerate(lst):
        if x in row:
            for j in sorted(range(len(row)), reverse=True):
                if row[j] == x:
                    result.append((i, j))
    return sorted(result, key=lambda x: (x[0], -x[1]))