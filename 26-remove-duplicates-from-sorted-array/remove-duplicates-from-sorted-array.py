from collections import Counter 
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        nums1=set(nums)
        nums1=list(nums1)
        nums1=sorted(nums1)
        for i in nums1 :
            while nums.count(i)>1:
                nums.remove(i)
        
        
        return len(nums)