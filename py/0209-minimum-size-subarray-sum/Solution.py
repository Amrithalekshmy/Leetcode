class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left=0
        sum=0
        cnt=len(nums)
        n=0
        for right,val in enumerate(nums):
            sum+=val
            while(sum>=target):
                n=1
                cnt=min(cnt,right-left+1)
                sum-=nums[left]
                left+=1
        if n==0:
            return 0
        return cnt
            
            
