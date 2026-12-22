class Solution:
    def setZeroes(self, m: List[List[int]]) -> None:
        rows,cols=len(m),len(m[0])
        rz=False
        for r in range(rows):
            for c in range(cols):
                if m[r][c]==0:
                    m[0][c]=0
                    if r>0:
                        m[r][0]=0
                    else:
                        rz=True
        for r in range(1,rows):
            for c in range(1,cols):
                if m[0][c]==0 or m[r][0]==0:
                    m[r][c]=0
        
        if m[0][0]==0:
            for r in range(rows):
                m[r][0]=0
        if rz:
            for c in range(cols):
                m[0][c]=0
        
        