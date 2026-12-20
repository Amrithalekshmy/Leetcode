class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        z=0
        for nz in range(0,len(nums)):
            if nums[nz]!=0:
                nums[z],nums[nz]=nums[nz],nums[z]
                z=z+1  
    
        