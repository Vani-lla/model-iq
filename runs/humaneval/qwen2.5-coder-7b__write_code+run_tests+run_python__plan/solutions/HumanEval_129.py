def minPath(grid, k):
    N = len(grid)
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def is_valid(x, y):
        return 0 <= x < N and 0 <= y < N

    def explore(x, y, path, steps):
        nonlocal min_path
        if steps == k:
            if not min_path or path < min_path:
                min_path = path.copy()
            return
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if is_valid(nx, ny) and grid[nx][ny] not in path:
                explore(nx, ny, path + [grid[nx][ny]], steps + 1)

    min_path = None
    for i in range(N):
        for j in range(N):
            explore(i, j, [grid[i][j]], 1)

    return min_path
