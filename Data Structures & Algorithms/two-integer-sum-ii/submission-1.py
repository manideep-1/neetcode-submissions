class Solution:
    def twoSum(self, nums: List[int], t: int) -> List[int]:
        l=0
        r=len(nums)-1
        while l<r:
            if t==nums[l]+nums[r]:
                return [l+1,r+1]
            elif t>nums[l]+nums[r]:
                l+=1
            else:
                r-=1
        return -1

        