import numpy as np

def is_playable(board, row, col):
    if row == 0:
        return True
    return board[row-1][col] != 0


def evaluate_window(window, piece, board, positions):
    score = 0
    opp_piece = 2 if piece == 1 else 1

    piece_count = window.count(piece)
    empty_count = window.count(0)
    opp_count = window.count(opp_piece)

    #find playable spots
    playable_spots = 0
    for (row, col) in positions:
        if board[row][col] == 0 and is_playable(board, row, col):
            playable_spots += 1

    if piece_count == 4:
        score += 10000
    elif piece_count == 3 and playable_spots == 1:
        score += 100
    elif piece_count == 2 and playable_spots >= 1:
        score += 10

    if opp_count == 4:
    score -= 10000
    elif opp_count == 3 and playable_spots == 1:
        score -= 120
    elif opp_count == 2 and playable_spots >= 1:
        score -= 10

    return score

def heuristic(board, piece):
    score = 0

    ROWS = 6
    COLS = 7

    # Center column bonus
    center_col = list(board[:, 3])
    score += center_col.count(piece) * 6

    # Horizontal windows
    for r in range(ROWS):
        for c in range(COLS - 3):
            window = [board[r][c+i] for i in range(4)]
            positions = [(r, c+i) for i in range(4)]
            score += evaluate_window(window, piece, board, positions)

    # Vertical windows
    for c in range(COLS):
        for r in range(ROWS - 3):
            window = [board[r+i][c] for i in range(4)]
            positions = [(r+i, c) for i in range(4)]
            score += evaluate_window(window, piece, board, positions)

    # Positive diagonal
    for r in range(ROWS - 3):
        for c in range(COLS - 3):
            window = [board[r+i][c+i] for i in range(4)]
            positions = [(r+i, c+i) for i in range(4)]
            score += evaluate_window(window, piece, board, positions)

    # Negative diagonal
    for r in range(3, ROWS):
        for c in range(COLS - 3):
            window = [board[r-i][c+i] for i in range(4)]
            positions = [(r-i, c+i) for i in range(4)]
            score += evaluate_window(window, piece, board, positions)
            
    return score
