class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row=[0]*9
        cols=[0]*9
        sq=[0]*9
        for r in range(9):
            for c in range(9):
                if board[r][c]==".":
                    continue
                val=int(board[r][c])-1
                mask=1<<val
                if mask&row[r]:
                    return False
                if mask&cols[c]:
                    return False
                if mask&sq[(r//3)*3+(c//3)]:
                    return False
                row[r]|=mask
                cols[c]|=mask
                sq[(r//3)*3+(c//3)]|=mask
        return True
                
        