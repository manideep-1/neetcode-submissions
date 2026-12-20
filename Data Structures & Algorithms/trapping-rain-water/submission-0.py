class Solution:
    def trap(self, h: List[int]) -> int:
        l,r,lm,rm=0,len(h)-1,h[0],h[len(h)-1]
        res=0
        while l<r:
            if lm<rm:
                l+=1
                lm=max(lm,h[l])
                res+=lm-h[l]
            else:
                r-=1
                rm=max(rm,h[r])
                res+=rm-h[r]
        return res

        