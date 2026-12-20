class Solution:
    def candy(self, r: List[int]) -> int:
        
        i=1
        n=len(r)
        res=n
        while i<n:
            if r[i]==r[i-1]:
                i+=1
                continue
            inc=0
            while i<n and r[i]>r[i-1]:
                inc+=1
                res+=inc
                i+=1
            dec=0
            while i<n and r[i]<r[i-1]:
                dec+=1
                res+=dec
                i+=1
            res-=min(inc,dec)
        return res
            

        