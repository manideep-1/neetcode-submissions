class Solution:
    def rotate(self, m: List[List[int]]) -> None:
        m.reverse()
        for i in range(len(m)):
            for j in range(i,len(m)):
                m[i][j],m[j][i]=m[j][i],m[i][j]
        