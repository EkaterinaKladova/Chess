board = [[" "]*8, [" "]*8, [" "]*8, [" "]*8, [" "]*8, [" "]*8, [" "]*8, [" "]*8]

class Empty:

    def __init__ (self):
        self.color = " "
        self.image = "▢"

class Piece:
    def __init__(self, row, col, color):
        self.image = None
        self.row = row
        self.col = col
        self.color = color
        self.dir = -1 if color == "w" else 1
        self.enemy = "b" if color == "w" else "w"

    def moveTo (self, row, col):
        board[row][col] = self
        board[self.row][self.col] = Empty()
        self.row = row
        self.col = col


class Pawn (Piece):
    def __init__(self, row, col, color):
        super().__init__(row, col, color)
        self.image = "♟" if color == "b" else "♙"
        self.firstMove = True 

    def validMoves (self):
        moves = []
        if board[self.row + self.dir][self.col].color == " ":
            moves.append([self.row + self.dir, self.col])
        if self.firstMove and board[self.row + 2 * self.dir][self.col].color == " ":
            moves.append([self.row + 2 * self.dir, self.col])
        if board[self.row + self.dir][self.col + 1].color == self.enemy:
            moves.append([self.row + self.dir, self.col + 1])
        if board[self.row + self.dir][self.col - 1].color == self.enemy:
            moves.append([self.row + self.dir, self.col - 1])
        return moves
    
    def moveTo (self, row, col):
        if row == 0 or row == 7:
            board[row][col] = Queen(row, col, self.color)
        else:
            board[row][col] = self
        board[self.row][self.col] = Empty()
        self.row = row
        self.col = col
        self.firstMove = False

class Knight (Piece):
    def __init__(self, row, col, color):
        super().__init__(row, col, color)
        self.image = "♞" if color == "b" else "♘"

class Bishop (Piece):
    def __init__(self, row, col, color):
        super().__init__(row, col, color)
        self.image = "♝" if color == "b" else "♗"

class Rook (Piece):
    def __init__(self, row, col, color):
        super().__init__(row, col, color)
        self.image = "♜" if color == "b" else "♖"

class Queen (Piece):
    def __init__(self, row, col, color):
        super().__init__(row, col, color)
        self.image = "♛" if color == "b" else "♕"

class King (Piece):
    def __init__(self, row, col, color):
        super().__init__(row, col, color)
        self.image = "♚" if color == "b" else "♔"

    def validMoves (self):
        moves = []
        for row in range(-1, 1):
            for col in range(-1, 1):
                if row == 0 and col == 0:
                    pass
                elif board[self.row + row][self.col + col].color == self.color:
                    pass
                else:
                    moves.append([self.row + row, self.col + col])
        
        return moves

def setup():
    for row in range(8):
        for col in range(8):
            board[row][col] = Empty()

    board[0][0] = Rook(0, 0, "b")
    board[0][1] = Knight(0, 1, "b")
    board[0][2] = Bishop(0, 2, "b")
    board[0][3] = Queen(0, 3, "b")
    board[0][4] = King(0, 4, "b")
    board[0][5] = Bishop(0, 5, "b")
    board[0][6] = Knight(0, 6, "b")
    board[0][7] = Rook(0, 7, "b")

    for idx in range(8):
        board[1][idx] = Pawn(1, idx, "b")

    board[7][0] = Rook(7, 0, "w")
    board[7][1] = Knight(7, 1, "w")
    board[7][2] = Bishop(7, 2, "w")
    board[7][3] = Queen(7, 3, "w")
    board[7][4] = King(7, 4, "w")
    board[7][5] = Bishop(7, 5, "w")
    board[7][6] = Knight(7, 6, "w")
    board[7][7] = Rook(7, 7, "w")

    for idx in range(8):
        board[6][idx] = Pawn(6, idx, "w")

def prettyPrint ():
    for row in board:
        for col in row:
            print(col.image, end=" ")
            
        print()

setup()

player = "w"
while True:
    prettyPrint()

    if player == "w":
        print("WHITE TURN")
    else:
        print("BLACK TURN")

    while True:
        try:
            og = input("Move from row, col: ").strip()
            ogrow = int(og[0])
            ogcol = int(og[-1])
            if board[ogrow][ogcol].color == player:
                break
        except Exception as e:
            print(e)
            pass
    
    while True:
        try:
            new = input("Move to row, col: ")
            newrow = int(new[0])
            newcol = int(new[-1])

            print(board[ogrow][ogcol].validMoves())
            if [newrow, newcol] in board[ogrow][ogcol].validMoves():
                board[ogrow][ogcol].moveTo(newrow, newcol)
                break
        except Exception as e:
            print(e)
            pass
    
    player = "w" if player == "b" else "b"