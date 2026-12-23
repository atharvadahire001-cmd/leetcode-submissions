class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        a=[]
        for i in range(rowIndex+1):
            b=[1]
            if i==1:
                b.append(1)
            if i>1:

                for j in range(i-1):
                    b.append(a[j]+a[j+1])
                b.append(a[-1])
            a=b
        return a
