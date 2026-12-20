class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        ps=[0]*n
        ss=[0]*n
        ans=[0]*n
        ps[0]=1
        ss[n-1]=1
        for i in range(1,n):
            ps[i]=nums[i-1]*ps[i-1]
        for i in range(n-2,-1,-1):
            ss[i]=nums[i+1]*ss[i+1]
        for i in range(n):
            ans[i]=ps[i]*ss[i]
        return ans
        