class Solution:
    def search(self, nums: List[int], t: int) -> int:
        l,r=0,len(nums)-1
        while l<=r:
            m=(l+r)//2
            if nums[m]==t:
                return m
            if nums[m]>=nums[l]:
                if nums[m]<t or nums[l]>t:
                    l=m+1
                else:
                    r=m-1
            else:
                if nums[m]>t or nums[r]<t:
                    r=m-1
                else:
                    l=m+1
        return -1
            

        