class Solution:
    def climbStairs(self, n: int) -> int:
        dp0=1
        dp1=1
        ans=0
        for i in range(n-1):
            dp0,dp1 = dp0+dp1,dp0
        return dp0
            
        