class Solution:
    def maxArea(self, h: List[int]) -> int:
        ans=0
        i=0
        j=len(h)-1
        while(i<j):
            temp=min(h[i],h[j])*(j-i)
            ans=max(ans,temp)
            if(h[i]<h[j]):
                i+=1
            else:
                j-=1
        return ans
        