class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for i in range(len(nums)):
            count[nums[i]] = 1 + count.get(nums[i],0)
        freq=[[] for i in range(len(nums)+1)]
        for a,b in count.items():
            freq[b].append(a)
        ans=[]
        for i in range(len(freq)-1,0,-1):
            for num in freq[i]:
                ans.append(num)
                print(ans)
                if (len(ans))==k:
                    return ans
