class Solution:
    def combinationSum(self, nums: List[int], t: int) -> List[List[int]]:
        ans=[]

        def dfs(i,curr,total):
            if total ==t:
                ans.append(curr.copy())
                return
            if i>=len(nums) or total>t:
                return
            curr.append(nums[i])
            dfs(i,curr,total+nums[i])
            curr.pop()
            dfs(i+1,curr,total)

        dfs(0,[],0)
        return ans