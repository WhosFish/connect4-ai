import numpy as np

ROW_COUNT = 6
COL_COUNT = 7

class Connect4:
    def __init__(self):
        self.board = np.zeros((ROW_COUNT, COL_COUNT), dtype=int)

    def print_board(self):
        print(np.flip(self.board, 0))

    def is_valid_move(self, col):
        return self.board[ROW_COUNT - 1][col] == 0

    def get_valid_moves(self):
        return [col for col in range(COL_COUNT) if self.is_valid_move(col)]

    def get_next_open_row(self, col):
        for r in range(ROW_COUNT):
            if self.board[r][col] == 0:
                return r

    def drop_piece(self, row, col, piece):
        self.board[row][col] = piece

    def make_move(self, col, piece):
        if self.is_valid_move(col):
            row = self.get_next_open_row(col)
            self.drop_piece(row, col, piece)
            return True
        return False

    def check_winner(self, piece):
        # horizontal
        for r in range(ROW_COUNT):
            for c in range(COL_COUNT - 3):
                if all(self.board[r][c+i] == piece for i in range(4)):
                    return True

        # vertical
        for c in range(COL_COUNT):
            for r in range(ROW_COUNT - 3):
                if all(self.board[r+i][c] == piece for i in range(4)):
                    return True

        # positive diagonal
        for r in range(ROW_COUNT - 3):
            for c in range(COL_COUNT - 3):
                if all(self.board[r+i][c+i] == piece for i in range(4)):
                    return True

        # negative diagonal
        for r in range(3, ROW_COUNT):
            for c in range(COL_COUNT - 3):
                if all(self.board[r-i][c+i] == piece for i in range(4)):
                    return True

        return False

    def is_terminal(self):
        return (
            self.check_winner(1)
            or self.check_winner(2)
            or len(self.get_valid_moves()) == 0
        )