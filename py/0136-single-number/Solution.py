class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        tot=0
        for i in range (len(nums)):
            tot^=nums[i]
        return tot