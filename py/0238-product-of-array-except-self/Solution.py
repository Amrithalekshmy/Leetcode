class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        answer=[0]*len(nums)
        left_mul=1
        right_mul=1
        for i in range (len(nums)):
            answer[i]=left_mul
            left_mul*=nums[i]
        for j in range(len(nums)-1,-1,-1):
            answer[j]*=right_mul
            right_mul*=nums[j]
        return answer

        
                