player1 = input("Does player 1 want to be red (r) or yellow (y): ")
player2 = ""
if player1 == "r":
    player2 = "y"
elif player1 == "y":
    player2 = "r"

activeplayer = player1
board = [
    ["", "", "", ""],
    ["", "", "", ""],
    ["", "", "", ""],
    ["", "", "", ""]
]


def play(row, colum):
    if row >= 4 or row < 0:
        print("Out of bounds please play inside the board.")
        return False
    elif colum >= 4 or colum < 0:
        print("Out of bounds please play inside the board.")
        return False

    if (board[row][colum] != ""):
        print("Square is already claimed!")
        return False
    board[row][colum] = activeplayer
    return True


def displayBoard():
    rowString = ""
    for row in board:
        for col in row:
            rowString = rowString + col + "| "

        print(rowString + "\n")
        rowString = ""


def extractMove(move):
    try:
        splitIndex = move.index(", ")
        return [move[0:splitIndex], move[splitIndex + 2:len(move)]]
    except:
        try:
            splitIndex = move.index(",")
            return [move[0:splitIndex], move[splitIndex + 1:len(move)]]
        except:
            print("Valid move not found!")
            return [-1]


def win():
    redCounter = 0
    yellowCounter = 0
    for row in board:
        for col in row:
            if (col == "r"):
                redCounter += 1
            if (col == "y"):
                yellowCounter += 1
        if redCounter == 4:
            print("Red Won")
            return True
        elif yellowCounter == 4:
            print("Yellow Won")
            return True

        redCounter = 0
        yellowCounter = 0

    redCounter = 0
    yellowCounter = 0

    for c in range(4):
        for r in range(4):
            if board[r][c] == "r":
                redCounter += 1
            elif board[r][c] == "y":
                yellowCounter += 1

        if redCounter == 4:
            print("Red Won")
            return True
        elif yellowCounter == 4:
            print("Yellow Won")
            return True

        redCounter = 0
        yellowCounter = 0

    redCounter = 0
    yellowCounter = 0

    if board[0][0] == "r" and board[1][1] == "r" and board[2][2] == "r" and board[3][3] == "r":
        print("Red Won")
        return True
    elif board[0][0] == "y" and board[1][1] == "y" and board[2][2] == "y" and board[3][3] == "y":
        print("Yellow Won")
        return True
    elif (board[0][3] == "r" and board[1][2] == "r" and board[2][1] == "r" and board[3][0] == "r"):
        print("Red Won")
        return True
    elif (board[0][3] == "y" and board[1][2] == "y" and board[2][1] == "y" and board[3][0] == "y"):
        print("Yellow Won")
        return True

    return False


def findAvailableRow(colIndex):
    for rowIndex in range(4):
        if (board[rowIndex][colIndex] != ""):
            return rowIndex - 1
    return 3

print(findAvailableRow(1))
print(extractMove("1, 2"))

while not win():
    displayBoard()
    move = input(activeplayer + ": Pick a column 0-3: ")
    colIndex = int(move)
    rowIndex = findAvailableRow(colIndex)

    wasSuccessful = play(rowIndex, colIndex)

    if wasSuccessful:
        if activeplayer == player1:
            activeplayer = player2
        else:
            activeplayer = player1
