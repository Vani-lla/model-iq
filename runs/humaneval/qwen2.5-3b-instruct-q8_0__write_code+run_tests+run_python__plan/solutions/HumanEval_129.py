def minPath(grid, k):
    def initialize_grid(grid):
        n = len(grid)
        dp = [[[float('inf')] * (k + 1) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                dp[i][j][1] = grid[i][j]
        return dp

    def fill_dp(dp, grid):
        n = len(grid)
        for length in range(2, k + 1):
            for i in range(n):
                for j in range(n):
                    for x, y in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:
                        if 0 <= x < n and 0 <= y < n:
                            dp[i][j][length] = min(dp[i][j][length], dp[x][y][length - 1])
        return dp

    def find_min_path(dp, grid):
        n = len(grid)
        min_path = float('inf')
        min_path_indices = None
        for i in range(n):
            for j in range(n):
                for length in range(1, k + 1):
                    if dp[i][j][length] < min_path:
                        min_path = dp[i][j][length]
                        min_path_indices = [(i, j, length)]
                    elif dp[i][j][length] == min_path:
                        min_path_indices.append((i, j, length))
        return min_path_indices

    def reconstruct_path(min_path_indices, grid):
        n = len(grid)
        path = []
        i, j, length = min_path_indices[0]
        path.append(grid[i][j])
        while length < k:
            min_next_value = float('inf')
            min_next_indices = []
            for x, y, length in min_path_indices:
                if length == length - 1:
                    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < n and 0 <= ny < n:
                            if grid[nx][ny] < min_next_value:
                                min_next_value = grid[nx][ny]
                                min_next_indices = [(nx, ny, length + 1)]
                            elif grid[nx][ny] == min_next_value:
                                min_next_indices.append((nx, ny, length + 1))
            i, j, length = min_next_indices[0]
            path.append(grid[i][j])
        return path

    dp = initialize_grid(grid)
    fill_dp(dp, grid)
    min_path_indices = find_min_path(dp, grid)
    return reconstruct_path(min_path_indices, grid)