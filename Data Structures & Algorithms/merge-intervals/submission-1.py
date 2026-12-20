class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        max_val = max(interval[0] for interval in intervals)

        mp = [0] * (max_val + 1)
        for start, end in intervals:
            mp[start] = max(end + 1, mp[start])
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




        