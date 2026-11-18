class MinesweeperGame:
    def __init__(self, n, k) -> None:
        self.n = n
        self.k = k
        self.minesweeper_map = self.generate_mine_sweeper_map()
        self.player_map = self.generate_playerMap()
        self.score = 0

    def generate_mine_sweeper_map(self):
        mine_positions = random.sample([(i, j) for i in range(self.n) for j in range(self.n)], self.k)
        map = [[0 for _ in range(self.n)] for _ in range(self.n)]
        for i, j in mine_positions:
            map[i][j] = 'X'
        for i in range(self.n):
            for j in range(self.n):
                if map[i][j] != 'X':
                    count = 0
                    for dx, dy in [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]:
                        ni, nj = i + dx, j + dy
                        if 0 <= ni < self.n and 0 <= nj < self.n and map[ni][nj] == 'X':
                            count += 1
                    map[i][j] = str(count)
        return map

    def generate_playerMap(self):
        return [['-' for _ in range(self.n)] for _ in range(self.n)]

    def check_won(self, map):
        return all(map[i][j] == '-' for i in range(self.n) for j in range(self.n))

    def sweep(self, x, y):
        if self.check_won(self.player_map):
            return True
        if self.minesweeper_map[x][y] == 'X':
            return False
        self.player_map[x][y] = self.minesweeper_map[x][y]
        return self.check_won(self.player_map)