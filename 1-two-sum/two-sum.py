class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        target_indices=[]
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):

                if nums[i]+nums[j]==target:
                    target_indices.append(i)
                    target_indices.append(j)
        return target_indices