def minPath(grid, k):
    n = len(grid)
    visited = [[False]*n for _ in range(n)]
    min_path = []
    def dfs(i, j, path, k):
        if k == 0:
            return path
        min_path = path
        for x, y in [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]:
            if 0 <= x < n and 0 <= y < n and not visited[x][y]:
                visited[x][y] = True
                new_path = dfs(x, y, path + [grid[x][y]], k-1)
                if new_path and (not min_path or new_path < min_path):
                    min_path = new_path
                visited[x][y] = False
        return min_path
    for i in range(n):
        for j in range(n):
            visited[i][j] = True
            path = dfs(i, j, [grid[i][j]], k)
            visited[i][j] = False
            if path:
                return path
    return []