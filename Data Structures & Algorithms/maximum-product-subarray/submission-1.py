class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        ans=nums[0]
        cmin,cmax=1,1
        for num in nums:
            t=num*cmax
            cmax=max(num,num*cmax,num*cmin)
            cmin=min(t,num*cmin,num)
            ans=max(ans,cmax)
        return ans
        