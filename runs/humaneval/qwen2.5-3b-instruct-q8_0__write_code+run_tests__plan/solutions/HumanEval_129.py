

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
        min_path_cell = None
        for i in range(n):
            for j in range(n):
                for length in range(1, k + 1):
                    if dp[i][j][length] < min_path:
                        min_path = dp[i][j][length]
                        min_path_cell = (i, j)
        return min_path_cell

    n = len(grid)
    dp = initialize_grid(grid)
    fill_dp(dp, grid)
    min_path_cell = find_min_path(dp, grid)
    path = [grid[min_path_cell[0]][min_path_cell[1]]]
    current_cell = min_path_cell
    for length in range(1, k):
        for x, y in [(current_cell[0] + 1, current_cell[1]), (current_cell[0] - 1, current_cell[1]), (current_cell[0], current_cell[1] + 1), (current_cell[0], current_cell[1] - 1)]:
            if 0 <= x < n and 0 <= y < n:
                if dp[x][y][length] == dp[current_cell[0]][current_cell[1]][length - 1] + 1:
                    current_cell = (x, y)
                    path.append(grid[x][y])
                    break
    return path[::-1]

