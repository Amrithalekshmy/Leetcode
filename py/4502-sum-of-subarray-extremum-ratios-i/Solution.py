class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        sum=0
        for i in range(len(nums)):
            for j in range(i,len(nums)):
                sub=nums[i:j+1]
                if min(sub)==0:
                    continue
                sum+=(max(sub)/min(sub))
        return sum