def max_fill(grid, capacity):
    import math

    rows, cols = len(grid), len(grid[0])
    total_water = sum(sum(row) for row in grid)
    bucket_fills = math.ceil(total_water / capacity)
    return bucket_fills
