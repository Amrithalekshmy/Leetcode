class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        l=0
        r=len(nums)-1
        
        if len(nums)==1:
            return 0
        if len(nums)==2:
            if nums[0]>nums[1]:
                return 0
            else:
                return 1
        while l<=r:
            mid=(l+r)//2
            if mid>r-1:
                break
            elif nums[mid]>nums[mid+1] and (mid==0 or nums[mid] > nums[mid-1]):
                return mid
            elif nums[mid]>nums[mid+1]:
                r=mid-1
            else:
                l=mid+1
        return mid



