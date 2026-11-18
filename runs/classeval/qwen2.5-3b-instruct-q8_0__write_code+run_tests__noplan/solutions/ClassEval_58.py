class MinesweeperGame:
    def __init__(self, n, k) -> None:
        self.n = n
        self.k = k
        self.minesweeper_map = self.generate_mine_sweeper_map()
        self.player_map = self.generate_playerMap()
        self.score = 0

    def generate_mine_sweeper_map(self):
        mine_positions = random.sample([(i, j) for i in range(self.n) for j in range(self.n)], self.k)
        map = [['-' for _ in range(self.n)] for _ in range(self.n)]
        for x, y in mine_positions:
            map[x][y] = 'X'
        for x in range(self.n):
            for y in range(self.n):
                if map[x][y] != 'X':
                    mine_count = sum(1 for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)] if 0 <= x + dx < self.n and 0 <= y + dy < self.n and map[x + dx][y + dy] == 'X')
                    map[x][y] = str(mine_count)
        return map

    def generate_playerMap(self):
        return [['-' for _ in range(self.n)] for _ in range(self.n)]

    def check_won(self, map):
        return all(map[i][j] == '-' for i in range(self.n) for j in range(self.n))

    def sweep(self, x, y):
        if self.player_map[x][y] == 'X':
            return False
        if self.player_map[x][y] != '-':
            return self.player_map
        self.player_map[x][y] = self.minesweeper_map[x][y]
        if self.check_won(self.player_map):
            return True
        return self.player_map
