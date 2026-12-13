import math
class Solution:
    def climbStairs(self, n: int) -> int:
        r=0
        r1=n//2 +1
        sum=0
        for i in range(r1):
            sum+=math.comb(n-i,i)

        return sum
        
