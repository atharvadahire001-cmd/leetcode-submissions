class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        ans=[]
        a=[]
        for i in range(numRows):
            b=[1]
            if i==1:
                b.append(1)
            if i>1:

                for j in range(i-1):
                    b.append(a[j]+a[j+1])
                b.append(a[-1])
            a=b
            ans.append(a)
        return ans


