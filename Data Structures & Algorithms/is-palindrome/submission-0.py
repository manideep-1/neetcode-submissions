class Solution:
    def isPalindrome(self, s: str) -> bool:
        i=0
        j=len(s)-1
        while (i<j):
            while i<j and not self.isAN(s[i]):
                i+=1
            while i<j and not self.isAN(s[j]):
                j-=1
            if s[i].lower()!=s[j].lower():
                return False
            i+=1
            j-=1
        return True
    def isAN(self,c):
        if (ord('a')<=ord(c)<=ord('z')) or (ord('A')<=ord(c)<=ord('Z')) or (ord('0')<=ord(c)<=ord('9')):
            return True
        return False


        