class PushBoxGame:
    def __init__(self, map):
        self.map = map
        self.player_row = 0
        self.player_col = 0
        self.targets = []
        self.boxes = []
        self.target_count = 0
        self.is_game_over = False
        self.init_game()

    def init_game(self):
        for row in range(len(self.map)):
            for col in range(len(self.map[row])):
                if self.map[row][col] == 'G':
                    self.targets.append((row, col))
                elif self.map[row][col] == 'X':
                    self.boxes.append((row, col))
                elif self.map[row][col] == 'O':
                    self.player_row, self.player_col = row, col

    def check_win(self):
        return len(self.boxes) == len(self.targets)

    def move(self, direction):
        if direction == 'w' and self.player_row > 0 and self.map[self.player_row - 1][self.player_col] != '#':
            self.player_row -= 1
        elif direction == 's' and self.player_row < len(self.map) - 1 and self.map[self.player_row + 1][self.player_col] != '#':
            self.player_row += 1
        elif direction == 'a' and self.player_col > 0 and self.map[self.player_row][self.player_col - 1] != '#':
            self.player_col -= 1
        elif direction == 'd' and self.player_col < len(self.map[0]) - 1 and self.map[self.player_row][self.player_col + 1] != '#':
            self.player_col += 1
        if self.check_win():
            self.is_game_over = True
        return self.is_game_over
