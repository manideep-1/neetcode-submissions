class Solution:
    def coinChange(self, coins: List[int], t: int) -> int:
        dp=[t+1]*(t+1)
        dp[0]=0
        for i in range(1,t+1):
            for c in coins:
                if i-c>=0:
                    dp[i]=min(dp[i],1+dp[i-c])
        if dp[t]==t+1:
            return -1
        return dp[t]