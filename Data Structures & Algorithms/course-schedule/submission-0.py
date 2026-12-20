class Solution:
    def canFinish(self, n: int, pre: List[List[int]]) -> bool:
        indegree=[0]*n
        adj=[[] for i in range(n)]
        for src,dest in pre:
            indegree[dest]+=1
            adj[src].append(dest)
        q=deque()
        done=0
        for i in range(n):
            if (indegree[i]==0):
                q.append(i)
        while q:
            node=q.popleft()
            done+=1
            for nei in adj[node]:
                indegree[nei]-=1
                if indegree[nei] == 0:
                    q.append(nei)
        return done==n

        