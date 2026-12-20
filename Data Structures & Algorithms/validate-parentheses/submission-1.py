class Solution:
    def isValid(self, st: str) -> bool:
        s=[]
        cto={')':'(',']':'[','}':'{'}
        for c in st:
            if c in cto:
                if s and s[-1]==cto[c]:
                    s.pop()
                else:
                    return False
            else:
                s.append(c)
        if s:
            return False
        return True



        