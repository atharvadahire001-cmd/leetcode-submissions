class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        if len(nums1)!=m:
            nums1[:]=nums1[:m]
        if len(nums2)!=n:
            nums2[:]=nums2[:n]
        for i in nums2:
            nums1.append(i)
        nums1[:]=sorted(nums1) 