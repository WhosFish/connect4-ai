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