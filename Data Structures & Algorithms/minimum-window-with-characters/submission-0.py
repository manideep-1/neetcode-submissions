class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t=="" or len(s)<len(t):
            return ""
        
        cT,w={},{}
        for c in t:
            cT[c]=cT.get(c,0)+1
        need,have=len(cT),0
        l=0
        res,resLen=[-1,-1],float("infinity")
        for r in range(len(s)):
            c=s[r]
            w[c]=w.get(c,0)+1
            if c in cT and w[c]==cT[c]:
                have+=1
            while have==need:
                if r-l+1<resLen:
                    resLen=r-l+1
                    res=[l,r]
                w[s[l]]-=1
                if s[l] in cT and w[s[l]]<cT[s[l]]:
                    have-=1
                l+=1
        return s[res[0]:res[1]+1] if resLen !=float("infinity") else ""
