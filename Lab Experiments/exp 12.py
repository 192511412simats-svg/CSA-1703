
board = [' '] * 9

def display():
    for i in range(0, 9, 3):
        print(board[i], '|', board[i+1], '|', board[i+2])

def winner(p):
    wins = [(0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)]
    return any(board[a] == board[b] == board[c] == p
               for a, b, c in wins)

def minimax(is_max):
    if winner('O'):
        return 1
    if winner('X'):
        return -1
    if ' ' not in board:
        return 0

    scores = []
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O' if is_max else 'X'
            scores.append(minimax(not is_max))
            board[i] = ' '

    return max(scores) if is_max else min(scores)

while True:
    display()
    move = int(input("Enter position (1-9): ")) - 1

    if move < 0 or move > 8 or board[move] != ' ':
        print("Invalid move!")
        continue

    board[move] = 'X'

    if winner('X'):
        display()
        print("You win!")
        break
    if ' ' not in board:
        display()
        print("Draw!")
        break

    best, score = -1, -2
    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            s = minimax(False)
            board[i] = ' '
            if s > score:
                best, score = i, s

    board[best] = 'O'

    if winner('O'):
        display()
        print("Computer wins!")
        break
    if ' ' not in board:
        display()
        print("Draw!")
        break
