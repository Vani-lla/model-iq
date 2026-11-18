class GomokuGame:
    def __init__(self, board_size):
        self.board_size = board_size
        self.board = [[' ' for _ in range(board_size)] for _ in range(board_size)]
        self.current_player = 'X'

    def make_move(self, row, col):
        if 0 <= row < self.board_size and 0 <= col < self.board_size and self.board[row][col] == ' ':
            self.board[row][col] = self.current_player
            if self.current_player == 'X':
                self.current_player = 'O'
            else:
                self.current_player = 'X'
            return True
        return False

    def _check_five_in_a_row(self, row, col, direction):
        dx, dy = direction
        count = 1
        for _ in range(4):
            if 0 <= row + dx < self.board_size and 0 <= col + dy < self.board_size and self.board[row + dx][col + dy] == self.current_player:
                count += 1
                row += dx
                col += dy
            else:
                break
        return count == 5

    def check_winner(self):
        for row in range(self.board_size):
            for col in range(self.board_size):
                if self._check_five_in_a_row(row, col, (0, 1)) or self._check_five_in_a_row(row, col, (1, 0)) or self._check_five_in_a_row(row, col, (1, 1)) or self._check_five_in_a_row(row, col, (1, -1)):
                    return self.current_player
        return None
