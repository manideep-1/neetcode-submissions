class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows=len(grid)
        cols=len(grid[0])
        ans=0
        dire=[[1,0],[-1,0],[0,1],[0,-1]]
        def dfs(r,c):
            if r<0 or c<0 or r>=rows or c>=cols or grid[r][c]=='0':
                return
            grid[r][c]='0'
            for nr,nc in dire:
                dfs(r+nr,c+nc)

        for i in range(rows):
            for j in range(cols):
                if grid[i][j]=='1':
                    dfs(i,j)
                    ans+=1
        return ans
        