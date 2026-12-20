class Solution:
    def climbStairs(self, n: int) -> int:
        s5=math.sqrt(5)
        phi=(1+s5)/2
        psi=(1-s5)/2
        n+=1
        return round((phi**n-psi**n)/s5)

        