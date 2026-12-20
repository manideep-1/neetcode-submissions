"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        d=defaultdict(int)
        for i in intervals:
            d[i.start]+=1
            d[i.end]-=1
        ans=0
        till=0
        for i in sorted(d.keys()):
            till+=d[i]
            ans=max(ans,till)
        return ans
        