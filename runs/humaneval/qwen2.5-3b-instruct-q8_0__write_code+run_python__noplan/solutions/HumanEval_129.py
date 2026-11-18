def minPath(grid, k):
    def dfs(x, y, path, visited, k):
        if k == 0:
            return path
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and (nx, ny) not in visited:
                visited.add((nx, ny))
                path.append(grid[nx][ny])
                result = dfs(nx, ny, path, visited, k - 1)
                if result:
                    return result
                path.pop()
                visited.remove((nx, ny))
        return None
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            visited = set([(i, j)])
            result = dfs(i, j, [grid[i][j]], visited, k - 1)
            if result:
                return result
    return []