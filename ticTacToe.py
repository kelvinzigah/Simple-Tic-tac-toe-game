
theBoard = {'top-L': ' ', 'top-M': ' ', 'top-R': ' ',
'mid-L': ' ', 'mid-M': ' ', 'mid-R': ' ',
'low-L': ' ', 'low-M': ' ', 'low-R': ' '}


def printBoard(theBoard):
    print(" | " + theBoard['top-L'] + " | " + theBoard['top-M'] + " | " + theBoard['top-R']+ " | " )
    print(" " + "-+-+--+-+--+-" + " ")
    print(" | " + theBoard['mid-L'] + " | " + theBoard['mid-M'] + " | " + theBoard['mid-R']+ " | " )
    print(" " + "-+-+--+-+--+-" + " ")
    print(" | " + theBoard['low-L'] + " | " + theBoard['low-M'] + " | " + theBoard['low-R']+ " | " )

def checkWin(theBoard, turn):
    wins = [
        ['top-L', 'top-M', 'top-R'],  # Top row
        ['mid-L', 'mid-M', 'mid-R'],  # Middle row
        ['low-L', 'low-M', 'low-R'],  # Bottom row
        ['top-L', 'mid-L', 'low-L'],  # Left column
        ['top-M', 'mid-M', 'low-M'],  # Middle column
        ['top-R', 'mid-R', 'low-R'],  # Right column
        ['top-L', 'mid-M', 'low-R'],  # Diagonal
        ['top-R', 'mid-M', 'low-L']  # Diagonal
    ]

    for combo in wins:
        a,b,c = combo #for row1, a = 'top-L' b = 'top-M' c = top-R etc

        if theBoard[a] == theBoard[b] == theBoard[c] and theBoard[a] != ' ':
            print(turn + " wins!")
            return True

    return False


printBoard(theBoard)
turn = 'X'

for i in range(9):
    print("It's " + turn + "'s turn.")
    move = input("Enter your move: ")
    while (move not in theBoard):
        move = input("Enter a valid move eg: top-L, mid-M, low-R: ")
    theBoard[move] = turn
    printBoard(theBoard)
    if checkWin(theBoard, turn):
        break

    turn = 'O' if turn == 'X' else 'X'

