def minPath(grid, k):
    N = len(grid)
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def is_valid(x, y):
        return 0 <= x < N and 0 <= y < N

    def get_neighbors(x, y):
        return [(x + dx, y + dy) for dx, dy in directions if is_valid(x + dx, y + dy)]

    def generate_paths(x, y, path, length):
        if length == k:
            paths.append(path[:])
            return
        for nx, ny in get_neighbors(x, y):
            generate_paths(nx, ny, path + [grid[nx][ny]], length + 1)

    paths = []
    for i in range(N):
        for j in range(N):
            generate_paths(i, j, [grid[i][j]], 1)

    min_path = min(paths, key=lambda p: p)
    return min_path
