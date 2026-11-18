def get_row(lst, x):
    result = []
    for i, row in enumerate(lst):
        for j, value in enumerate(row[::-1]):  # Reverse row to sort by columns in descending order
            if value == x:
                result.append((i, len(row) - 1 - j))  # Adjust column index
    result.sort(key=lambda x: (x[0], x[1]))  # Sort by rows in ascending order and then by columns in descending order
    return result
