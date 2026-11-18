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
        self.player_row, self.player_col = self.find_player()

    def find_player(self):
        for row in range(len(self.map)):
            for col in range(len(self.map[row])):
                if self.map[row][col] == 'O':
                    return row, col

    def check_win(self):
        return len(self.boxes) == len(self.targets)

    def move(self, direction):
        new_row, new_col = self.player_row, self.player_col
        if direction == 'w':
            new_row -= 1
        elif direction == 's':
            new_row += 1
        elif direction == 'a':
            new_col -= 1
        elif direction == 'd':
            new_col += 1
        if self.map[new_row][new_col] != '#' and (new_row, new_col) not in self.boxes:
            self.player_row, self.player_col = new_row, new_col
            if (new_row, new_col) in self.targets:
                self.boxes.remove((new_row, new_col))
                self.target_count += 1
            if self.check_win():
                self.is_game_over = True
            return self.is_game_over
        return False