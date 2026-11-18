def max_fill(grid, capacity):
    import math
    total_operations = 0
    for row in grid:
        num_buckets_needed = row.count(1) // capacity
        if num_buckets_needed * capacity < row.count(1):
            total_operations += 1
        total_operations += num_buckets_needed
    return total_operations