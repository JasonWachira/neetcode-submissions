class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            for j in range(len(board[i])):
                for k in range(j+1, 9):
                    if board[i][j] == board[i][k] and board[i][k] != ".":
                        return False
        
                
        for i in range(9):
            for j in range(9):
                for k in range(j+1, 9):
                    if board[j][i] == board[k][i] and board[k][i] != ".":
                        return False

        for row in range(0, 9, 3):
            for col in range(0, 9, 3):
                for i in range(row, row+3):
                    for j in range(col, col+3):
                        for k in range(row, row+3):
                            for l in range(col, col+3):
                                if (i,j) != (k,l):
                                    if board[i][j] == board[k][l] and board[i][j] != ".":
                                        return False
    

        return True