class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        maxV=max(intervals[i][0] for i in range(len(intervals)))
        mp=[0]*(maxV+1)
        for i in range(len(intervals)):
            mp[intervals[i][0]]=max(intervals[i][1]+1,mp[intervals[i][0]])
        si,h=-1,-1
        ans=[]
        for i in range(len(mp)):
            if mp[i]!=0:
                if si==-1:
                    si=i
                h=max(h,mp[i]-1)
            if h==i:
                ans.append([si,h])
                h=-1
                si=-1
        if si!=-1:
            ans.append([si,h])
        return ans




        