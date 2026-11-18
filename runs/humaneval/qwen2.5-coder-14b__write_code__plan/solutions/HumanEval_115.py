def max_fill(grid, capacity):
    total_water_units = sum(sum(row) for row in grid)
    bucket_lowerings = total_water_units // capacity
    if total_water_units % capacity != 0:
        bucket_lowerings += 1
    return bucket_lowerings