class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        ans=[]
        dir=[(0,1),(1,0),(0,-1),(-1,0)]
        steps=[len(matrix[0]),len(matrix)-1]
        r,c,d=0,-1,0
        while steps[d&1]:
            for i in range(steps[d&1]):
                r+=dir[d][0]
                c+=dir[d][1]
                ans.append(matrix[r][c])
            steps[d&1]-=1
            d+=1
            d%=4
        return ans
        