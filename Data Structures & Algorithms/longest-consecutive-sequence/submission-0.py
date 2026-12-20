class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s=set(nums)
        ans=0
        for el in s:
            if el-1 not in s:
                l=1
                while el+l in s:
                    l+=1
                ans=max(ans,l)
        return ans

        