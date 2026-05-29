import sys
import math
import random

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

def next_player(player):
    return 'O' if player == 'X' else 'X'

class MCTSNode:
    def __init__(self, board, player, parent=None, last_move=None):
        self.board = list(board)
        self.player = player
        self.parent = parent
        self.last_move = last_move
        self.visits = 0
        self.wins = 0.0
        self.children = {}
        self.untried_moves = get_available_moves(self.board)

    def is_fully_expanded(self):
        return len(self.untried_moves) == 0

    def is_terminal(self):
        return is_winner(self.board, 'X') or is_winner(self.board, 'O') or is_board_full(self.board)

def select_child(node):
    best_score = -float('inf')
    best_children = []
    for move, child in node.children.items():
        uct = (child.wins / child.visits) + 1.41 * math.sqrt(math.log(node.visits) / child.visits)
        if uct > best_score:
            best_score = uct
            best_children = [child]
        elif uct == best_score:
            best_children.append(child)
    return random.choice(best_children)

def expand(node):
    move = node.untried_moves.pop()
    next_p = next_player(node.player)
    next_board = list(node.board)
    next_board[move] = next_p
    child = MCTSNode(next_board, next_p, parent=node, last_move=move)
    node.children[move] = child
    return child

def simulate(node):
    temp_board = list(node.board)
    current_p = node.player
    while not (is_winner(temp_board, 'X') or is_winner(temp_board, 'O') or is_board_full(temp_board)):
        current_p = next_player(current_p)
        moves = [i for i, cell in enumerate(temp_board) if cell == ' ']
        if not moves:
            break
        move = random.choice(moves)
        temp_board[move] = current_p
    if is_winner(temp_board, 'X'):
        return 'X'
    if is_winner(temp_board, 'O'):
        return 'O'
    return 'draw'

def backpropagate(node, winner):
    curr = node
    while curr is not None:
        curr.visits += 1
        if winner == 'draw':
            curr.wins += 0.5
        elif winner == curr.player:
            curr.wins += 1.0
        curr = curr.parent

def get_best_move(board, ai_player, iterations=1000):
    root = MCTSNode(board, next_player(ai_player))
    for _ in range(iterations):
        node = root
        while not node.is_terminal() and node.is_fully_expanded():
            node = select_child(node)
        if not node.is_terminal() and not node.is_fully_expanded():
            node = expand(node)
        winner = simulate(node)
        backpropagate(node, winner)
    best_move = None
    best_visits = -1
    for move, child in root.children.items():
        if child.visits > best_visits:
            best_visits = child.visits
            best_move = move
    return best_move

def main():
    board = [' '] * 9
    print("Welcome to Tic-Tac-Toe (MCTS AI)")
    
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
            move = get_best_move(board, ai_player, 1000)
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
