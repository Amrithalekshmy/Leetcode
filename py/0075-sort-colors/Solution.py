class Solution:
    def sortColors(self, nums: list[int]) -> None:
        for i in range(len(nums)-1):
            l=min(nums[i:])
            min_index=nums.index(l,i)
            nums[min_index],nums[i]=nums[i],nums[min_index]
        
        