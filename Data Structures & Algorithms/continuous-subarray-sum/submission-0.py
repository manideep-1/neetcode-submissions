class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        ps={0:-1}
        cs=0
        for i,num in enumerate(nums):
            cs+=num
            r=cs%k
            if r not in ps:
                ps[r]=i
            if i-ps[r]>1:
                return True
        return False            
        