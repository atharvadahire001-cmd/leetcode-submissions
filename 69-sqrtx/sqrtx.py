class Solution:
    def mySqrt(self, x: int) -> int:
        i=1
        cd=2
        n=1
        while x>0:
            
            x=x-(1+(n-1)*2)
            n+=1
            i+=1
        
        if x==0:
            return i-1
        else:
            return i-2