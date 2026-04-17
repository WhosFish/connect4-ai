import pytest
import time
import math

from connect4_env import Connect4
from minimax import minimax
from heuristic import heuristic


# ________________________
# GAME LOGIC TESTS
# ________________________

def test_horizontal_win():
    game = Connect4()
    for col in range(4):
        game.make_move(col, 1)
    assert game.check_winner(1)


def test_vertical_win():
    game = Connect4()
    for _ in range(4):
        game.make_move(0, 1)
    assert game.check_winner(1)


def test_diagonal_win():
    game = Connect4()

    game.make_move(0,1)
    game.make_move(1,2); game.make_move(1,1)
    game.make_move(2,2); game.make_move(2,2); game.make_move(2,1)
    game.make_move(3,2); game.make_move(3,2); game.make_move(3,2); game.make_move(3,1)

    assert game.check_winner(1)


def test_terminal_state_draw():
    game = Connect4()

    # Fill board alternating pieces (simple draw pattern)
    for c in range(7):
        for r in range(6):
            piece = 1 if (r + c) % 2 == 0 else 2
            game.make_move(c, piece)

    assert game.is_terminal()


# ________________________
# AI BEHAVIOR TESTS
# ________________________

def test_ai_wins_when_possible():
    game = Connect4()

    game.make_move(0,1)
    game.make_move(1,1)
    game.make_move(2,1)

    move, _ = minimax(game, 4, True)
    assert move == 3


def test_ai_blocks_opponent():
    game = Connect4()

    game.make_move(0,2)
    game.make_move(1,2)
    game.make_move(2,2)

    move, _ = minimax(game, 4, True)
    assert move == 3


def test_ai_returns_valid_move():
    game = Connect4()
    move, _ = minimax(game, 3, True)
    assert move in game.get_valid_moves()


# ________________________
# HEURISTIC TESTS
# ________________________

def test_center_preference():
    game_center = Connect4()
    game_center.make_move(3,1)
    center_score = heuristic(game_center.board, 1)

    game_edge = Connect4()
    game_edge.make_move(0,1)
    edge_score = heuristic(game_edge.board, 1)

    assert center_score > edge_score


def test_three_in_row_scoring():
    game = Connect4()

    game.make_move(0,1)
    game.make_move(1,1)
    game.make_move(2,1)

    score = heuristic(game.board, 1)
    assert score > 0


def test_blocking_penalty():
    game = Connect4()

    game.make_move(0,2)
    game.make_move(1,2)
    game.make_move(2,2)

    score = heuristic(game.board, 1)
    assert score < 0


# =========================
# PERFORMANCE TESTS
# =========================

def test_algorithm_runs_within_time():
    game = Connect4()

    start = time.time()
    minimax(game, 4, True)
    runtime = time.time() - start

    # Ensure algorithm runs in reasonable time
    assert runtime < 2


#_________________________
#QUANTIFY PERFORMANCE
#_________________________

import time

depths = [2, 3, 4, 5]

for d in depths:
    game = Connect4()
    start = time.time()
    minimax(game, d, True)
    print(f"Depth {d}: {time.time() - start:.4f}s")


# ________________________
# FULL GAME TEST
# ________________________

def test_full_game_runs_to_completion():
    game = Connect4()
    turn = True

    move_count = 0

    while not game.is_terminal():
        move, _ = minimax(game, 3, turn)
        piece = 1 if turn else 2

        assert move in game.get_valid_moves()

        game.make_move(move, piece)
        turn = not turn
        move_count += 1

        # Safety check (should never exceed board size)
        assert move_count <= 42

    assert game.is_terminal()