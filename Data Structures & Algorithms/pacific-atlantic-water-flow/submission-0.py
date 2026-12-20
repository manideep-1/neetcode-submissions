class Solution:
    def pacificAtlantic(self, h: List[List[int]]) -> List[List[int]]:
        pac,atl=set(),set()
        rows=len(h)
        cols=len(h[0])

        def dfs(r,c,vis,ph):
            if (r,c) in vis or r<0 or c<0 or r==rows or c==cols or h[r][c]<ph:
                return 
            vis.add((r,c))
            dfs(r+1,c,vis,h[r][c])
            dfs(r,c+1,vis,h[r][c])
            dfs(r-1,c,vis,h[r][c])
            dfs(r,c-1,vis,h[r][c])
            return
        for c in range(cols):
            dfs(0,c,pac,h[0][c])
            dfs(rows-1,c,atl,h[rows-1][c])
        for r in range(rows):
            dfs(r,0,pac,h[r][0])
            dfs(r,cols-1,atl,h[r][cols-1])
        ans=[]
        for r in  range(rows):
            for c in  range(cols):
                if (r,c) in atl and (r,c) in pac:
                    ans.append([r,c])
        return ans



        