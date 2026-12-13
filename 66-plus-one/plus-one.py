class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        digit=0
        for i in range(len(digits)):
            digit+=(digits[-i-1])*(10**i) 
        digit+=1
        digit=str(digit)
        return [int(c) for c in digit]