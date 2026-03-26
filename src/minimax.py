from connect4_env import Connect4
from heuristic import heuristic
import math

def minimax(game, depth, maximizingPlayer):
    valid_moves = game.get_valid_moves()
    terminal = game.is_terminal()

    # Base case
    if depth == 0 or terminal:
        if terminal:
            if game.check_winner(1):
                return None, 1000000 #score so high always picks this 
            elif game.check_winner(2):
                return None, -1000000 #score so low always avoids this
            else:
                return None, 0
        else:
            return None, heuristic(game.board, 1)

    # Maximizing player
    if maximizingPlayer:
        best_score = -math.inf
        best_move = valid_moves[0]

        for col in valid_moves:
            temp_game = Connect4()
            temp_game.board = game.board.copy()
            temp_game.make_move(col, 1)

            new_score = minimax(temp_game, depth-1, False)[1]

            if new_score > best_score:
                best_score = new_score
                best_move = col

        return best_move, best_score

    # Minimizing player
    else:
        best_score = math.inf
        best_move = valid_moves[0]

        for col in valid_moves:
            temp_game = Connect4()
            temp_game.board = game.board.copy()
            temp_game.make_move(col, 2)

            new_score = minimax(temp_game, depth-1, True)[1]

            if new_score < best_score:
                best_score = new_score
                best_move = col

        return best_move, best_score

    
    
