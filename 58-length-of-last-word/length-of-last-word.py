class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        k=len(s)
        i=0
        while s[i]==' ':
            s=s[i+1:]
        while  s[-1-i]==' ':
            s=s[:-1-i]
         
        while i<len(s):
            if s[i]==' ':
                s=s[i+1:]
                i=0
                continue
            i+=1
        return len(s)
            