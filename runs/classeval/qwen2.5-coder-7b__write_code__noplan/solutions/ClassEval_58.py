import random

class MinesweeperGame:
    def __init__(self, n, k) -> None:
        self.n = n
        self.k = k
        self.minesweeper_map = self.generate_mine_sweeper_map()
        self.player_map = self.generate_playerMap()
        self.score = 0

    def generate_mine_sweeper_map(self):
        mine_positions = random.sample(range(self.n * self.n), self.k)
        minesweeper_map = [[0 for _ in range(self.n)] for _ in range(self.n)]
        for pos in mine_positions:
            row, col = pos // self.n, pos % self.n
            minesweeper_map[row][col] = 'X'
            for i in range(max(0, row-1), min(self.n, row+2)):
                for j in range(max(0, col-1), min(self.n, col+2)):
                    if minesweeper_map[i][j] != 'X':
                        minesweeper_map[i][j] += 1
        return minesweeper_map

    def generate_playerMap(self):
        return [['-' for _ in range(self.n)] for _ in range(self.n)]

    def check_won(self, map):
        for row in map:
            for cell in row:
                if cell != '-' and cell != 'X':
                    return False
        return True

    def sweep(self, x, y):
        if self.minesweeper_map[x][y] == 'X':
            return False
        elif self.minesweeper_map[x][y] != 0:
            self.player_map[x][y] = self.minesweeper_map[x][y]
        else:
            self.player_map[x][y] = 0
            for i in range(max(0, x-1), min(self.n, x+2)):
                for j in range(max(0, y-1), min(self.n, y+2)):
                    if self.player_map[i][j] == '-':
                        self.sweep(i, j)
        return self.check_won(self.player_map)
