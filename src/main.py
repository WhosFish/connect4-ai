"""""
from connect4_env import Connect4
game = Connect4()

game.make_move(3, 1)
game.make_move(3, 2)
game.make_move(4, 1)
game.make_move(4, 2)
game.make_move(5, 1)
game.make_move(5, 2)
game.make_move(6, 1)

game.print_board()

print("Player 1 win?", game.check_winner(1))

"""""

from connect4_env import Connect4
from minimax import minimax

AI_PIECE = 1
HUMAN_PIECE = 2

game = Connect4()
ai_turn = True

while not game.is_terminal():
    game.print_board()

    if ai_turn:
        print("AI thinking...")
        col, score = minimax(game, 4, True)
        game.make_move(col, AI_PIECE)
    else:
        col = int(input("Enter column (0-6): "))
        game.make_move(col, HUMAN_PIECE)

    ai_turn = not ai_turn

game.print_board()

if game.check_winner(AI_PIECE):
    print("AI wins!")
elif game.check_winner(HUMAN_PIECE):
    print("You win!")
else:
    print("Draw!")
