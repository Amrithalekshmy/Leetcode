class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        l=[0]*len(nums)
        mul=1
        for i in range(len(nums)):
            l[i]=mul
            mul*=nums[i]
        mul=1
        for j in range(len(nums)-1,-1,-1):
            l[j]*=mul
            mul*=nums[j]
            
        return l


        
                