class Solution:
    def twoSum(self, n: List[int], t: int) -> List[int]:
        h={}
        for i in range(len(n)):
            if t-n[i] in h:
                return [h[t-n[i]],i]
            else:
                h[n[i]]=i
        return []

        