class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            sac=set()
            for j in range(9):
                if board[i][j] in sac:
                    return False
                elif board[i][j]!=".":
                    sac.add(board[i][j])
        for i in range(9):
            sac=set()
            for j in range(9):
                if board[j][i] in sac:
                    return False
                elif board[j][i]!=".":
                    sac.add(board[j][i])
        for k in range(0,7,3):
            for m in range(0,7,3):
                sac=set()
                for i in range(k,k+3):
                    for j in range(m,m+3):
                        if board[i][j] in sac:
                            return False
                        elif board[i][j]!=".":
                            sac.add(board[i][j])

        
        return True