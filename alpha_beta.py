import sys

def print_board(board):
    print(f"\n {board[0]} | {board[1]} | {board[2]} ")
    print("-----------")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("-----------")
    print(f" {board[6]} | {board[7]} | {board[8]} \n")

def is_winner(board, player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]
    return any(all(board[cell] == player for cell in condition) for condition in win_conditions)

def is_board_full(board):
    return ' ' not in board

def get_available_moves(board):
    return [i for i, cell in enumerate(board) if cell == ' ']

def alpha_beta(board, depth, alpha, beta, is_maximizing, ai_player, human_player):
    if is_winner(board, ai_player):
        return 10 - depth
    if is_winner(board, human_player):
        return depth - 10
    if is_board_full(board):
        return 0

    if is_maximizing:
        best_score = -float('inf')
        for move in get_available_moves(board):
            board[move] = ai_player
            score = alpha_beta(board, depth + 1, alpha, beta, False, ai_player, human_player)
            board[move] = ' '
            best_score = max(best_score, score)
            alpha = max(alpha, score)
            if beta <= alpha:
                break
        return best_score
    else:
        best_score = float('inf')
        for move in get_available_moves(board):
            board[move] = human_player
            score = alpha_beta(board, depth + 1, alpha, beta, True, ai_player, human_player)
            board[move] = ' '
            best_score = min(best_score, score)
            beta = min(beta, score)
            if beta <= alpha:
                break
        return best_score

def get_best_move(board, ai_player, human_player):
    best_score = -float('inf')
    best_move = None
    for move in get_available_moves(board):
        board[move] = ai_player
        score = alpha_beta(board, 0, -float('inf'), float('inf'), False, ai_player, human_player)
        board[move] = ' '
        if score > best_score:
            best_score = score
            best_move = move
    return best_move

def main():
    board = [' '] * 9
    print("Welcome to Tic-Tac-Toe (Alpha-Beta AI)")
    
    while True:
        choice = input("Do you want to play first? (y/n): ").strip().lower()
        if choice in ['y', 'n']:
            break
        print("Invalid input. Please enter 'y' or 'n'.")
    
    if choice == 'y':
        human_player = 'X'
        ai_player = 'O'
        turn = 'human'
    else:
        human_player = 'O'
        ai_player = 'X'
        turn = 'ai'
        
    print(f"You are '{human_player}'. The AI is '{ai_player}'.")
    print_board(board)
    
    while not is_board_full(board) and not is_winner(board, human_player) and not is_winner(board, ai_player):
        if turn == 'human':
            moves = get_available_moves(board)
            print(f"Available moves: {[m + 1 for m in moves]}")
            try:
                move_input = int(input("Enter your move (1-9): ").strip()) - 1
                if move_input not in moves:
                    print("Invalid move. Try again.")
                    continue
            except ValueError:
                print("Please enter a valid number.")
                continue
            board[move_input] = human_player
            print_board(board)
            turn = 'ai'
        else:
            print("AI is thinking...")
            move = get_best_move(board, ai_player, human_player)
            if move is not None:
                board[move] = ai_player
                print(f"AI chose position {move + 1}")
                print_board(board)
            turn = 'human'
            
    if is_winner(board, human_player):
        print("Congratulations! You won!")
    elif is_winner(board, ai_player):
        print("AI wins! Game over.")
    else:
        print("It's a draw!")

if __name__ == '__main__':
    main()
