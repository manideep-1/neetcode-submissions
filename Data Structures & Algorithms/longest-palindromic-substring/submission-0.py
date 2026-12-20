class Solution:
    def longestPalindrome(self, s: str) -> str:
        def manacher(s):
            t='#'+'#'.join(s)+'#'
            l,r,n=0,0,len(t)
            p=[0]*n
            for i in range(n):
                p[i]=max(0,min(r-i,p[l+r-i]))
                while (i+p[i]+1<n and i-p[i]-1>=0 and t[i+p[i]+1]==t[i-p[i]-1]):
                    p[i]+=1
                if i+p[i]>r:
                    l,r=i-p[i],i+p[i] 
            return p
        p=manacher(s)
        rl,ci=max((v,i) for i,v in enumerate(p))
        ri=(ci-rl)//2
        return s[ri:ri+rl]