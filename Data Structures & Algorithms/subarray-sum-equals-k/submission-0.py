class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        d={0:1}
        cs=0
        res=0
        for num in nums:
            cs+=num
            diff=cs-k
            res+=d.get(diff,0)
            d[cs]=1+d.get(cs,0)
        return res


        