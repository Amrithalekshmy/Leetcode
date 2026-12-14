import math
class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        l=1
        r=max(nums)
        mini=r
        
        while l<=r:
            sums=0
            mid=(l+r)//2
            for i in nums:
                sums+=math.ceil(i/mid)
            if sums<=threshold:
                mini=mid
                r=mid-1
            else:
                l=mid+1
        return mini