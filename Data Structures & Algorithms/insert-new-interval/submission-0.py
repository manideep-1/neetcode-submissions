class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        if not intervals:
            return [newInterval]
        ans=[]
        n=len(intervals)
        l=0
        r=n-1
        ind=0
        while l<=r:
            m=(l+r)//2
            if intervals[m][0]<newInterval[0]:
                l=m+1
            else:
                r=m-1
        intervals.insert(l,newInterval)

        for i in range(len(intervals)):
            if not ans or ans[-1][1]<intervals[i][0]:
                ans.append(intervals[i])
            else:
                ans[-1][1]=max(ans[-1][1],intervals[i][1])
        return ans

           



        