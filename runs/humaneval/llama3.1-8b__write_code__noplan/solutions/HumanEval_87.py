def get_row(lst, x):
    return [(i, j) for i, row in enumerate(lst) for j, val in enumerate(row) if val == x]
print(get_row([[1,2,3,4,5,6], [1,2,3,4,1,6], [1,2,3,4,5,1]], 1))