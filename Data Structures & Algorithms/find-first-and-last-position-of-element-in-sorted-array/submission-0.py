class Solution:
    def searchRange(self, nums: List[int], t: int) -> List[int]:
        l=self.bs(nums,t,True)
        r=self.bs(nums,t,False)
        return [l,r]

    def bs(self,nums,t,lb):
        i=-1
        l=0
        r=len(nums)-1
        while l<=r:
            m=(l+r)//2
            if nums[m]==t:
                i=m
                if lb:
                    r=m-1
                else:
                    l=m+1
            elif nums[m]<t:
                l=m+1
            else:
                r=m-1
        return i

    