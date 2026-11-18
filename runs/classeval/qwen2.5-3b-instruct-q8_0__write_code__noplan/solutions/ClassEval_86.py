class TicTacToe:
    def __init__(self, N=3):
        self.board = [[' ' for _ in range(N)] for _ in range(3)]
        self.current_player = 'X'

    def make_move(self, row, col):
        if 0 <= row < 3 and 0 <= col < 3 and self.board[row][col] == ' ':
            self.board[row][col] = self.current_player
            self.current_player = 'O' if self.current_player == 'X' else 'X'
            return True
        return False

    def check_winner(self):
        directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
        for i in range(3):
            for j in range(3):
                if self.board[i][j] != ' ':
                    for dx, dy in directions:
                        count = 1
                        for x, y in [(i + k * dx, j + k * dy) for k in range(2)]:
                            if 0 <= x < 3 and 0 <= y < 3 and self.board[x][y] == self.board[i][j]:
                                count += 1
                        if count == 3:
                            return self.board[i][j]
        return None

    def is_board_full(self):
        return all([cell == ' ' for row in self.board for cell in row])
