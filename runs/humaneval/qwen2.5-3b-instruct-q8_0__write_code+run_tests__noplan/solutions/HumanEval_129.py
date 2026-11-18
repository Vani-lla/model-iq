
def minPath(grid, k):
    def dfs(x, y, path, visited, k):
        if k == 0:
            return path
        min_path = None
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and (nx, ny) not in visited:
                visited.add((nx, ny))
                new_path = dfs(nx, ny, path + [grid[nx][ny]], visited, k - 1)
                visited.remove((nx, ny))
                if min_path is None or (new_path and new_path < min_path):
                    min_path = new_path
        return min_path
    return dfs(0, 0, [grid[0][0]], {(0, 0)}, k - 1)
