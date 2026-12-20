class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj=[[] for i in range(n)]
        for s,d in edges:
            adj[s].append(d)
            adj[d].append(s)
        vis=[False]*n

        def bfs(node):
            q=deque([node])
            while q:
                node=q.popleft()
                vis[node]=True
                for nei in adj[node]:
                    if not vis[nei]:
                        q.append(nei)
        res=0
        for i in range(n):
            if not vis[i]:
                bfs(i)
                res+=1
        return res
            
        
        