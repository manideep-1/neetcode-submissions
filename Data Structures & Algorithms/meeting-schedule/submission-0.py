"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, i: List[Interval]) -> bool:
        i.sort(key= lambda i: i.start)
        for k in range(1,len(i)):
            s=i[k-1]
            e=i[k]
            if(s.end>e.start):
                return False
        return True






