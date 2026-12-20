class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        ans=0
        pe=intervals[0][1]
        for s,e in intervals[1:]:
            if pe<=s:
                pe=e
            else:
                ans+=1
                pe=min(pe,e)
        return ans


        