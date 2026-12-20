class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l=1
        r=max(piles)
        ans=r
        while l<=r:
            m=(l+r)//2
            t=0
            for p in piles:
                t+=math.ceil(float(p)/m)
            if t<=h:
                ans=m
                r=m-1
            else:
                l=m+1
        return ans

            

        