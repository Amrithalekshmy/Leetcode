class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        a=max(nums)
        inp=nums.index(a)
        return inp