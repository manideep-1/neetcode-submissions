class Solution:
    def searchMatrix(self, m: List[List[int]], t: int) -> bool:
        l=0
        R=len(m)
        C=len(m[0])
        r=R*C-1
        while l<=r:
            mid=(l+r)//2
            row=mid//C
            col=mid%C
            if m[row][col]==t:
                return True
            elif m[row][col]>t:
                r=mid-1
            else:
                l=mid+1
        return False
        
        