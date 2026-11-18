def max_fill(grid, capacity):
    import math
    total_operations = 0
    for row in grid:
        total_operations += math.ceil(sum(row) / capacity)
    return total_operations