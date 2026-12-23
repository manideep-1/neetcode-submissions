class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        c1,c2={},{}
        for i in range(len(s1)):
            c1[s1[i]]=1+c1.get(s1[i],0)
            c2[s2[i]]=1+c2.get(s2[i],0)
        l=0
        match=0
        for c in c1:
            if c in c2 and c1[c]==c2[c]:
                match+=1
        for r in range(len(s1),len(s2)):
            if match==len(c1):
                return True
            c2[s2[r]]=1+c2.get(s2[r],0)
            if s2[r] in c1 and c1[s2[r]]==c2[s2[r]]:
                match+=1
            elif s2[r] in c1 and c1[s2[r]]+1==c2[s2[r]]:
                match-=1
            c2[s2[l]]-=1
            if s2[l] in c1 and c1[s2[l]]==c2[s2[l]]:
                match+=1
            elif s2[l] in c1 and c1[s2[l]]-1==c2[s2[l]]:
                match-=1

            l+=1
        return match==len(c1)
            
        