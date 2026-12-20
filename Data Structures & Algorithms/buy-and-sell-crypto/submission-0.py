class Solution:
    def maxProfit(self, p: List[int]) -> int:
        m=0
        l=0
        r=1
        while r<len(p):
            if p[l]<p[r]:
                m=max(m,p[r]-p[l])
            else:
                l=r
            r+=1
        return m


        