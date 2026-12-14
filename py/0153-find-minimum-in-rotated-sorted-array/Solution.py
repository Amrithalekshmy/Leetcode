class Solution:
    def findMin(self, nums: list[int]) -> int:
        l=0
        r=len(nums)-1
        mini=nums[0]
        while l<=r:
            mid=(l+r)//2
            if nums[mid]>nums[r]:
                l=mid+1
            else:
                mini=min(nums[mid],mini)
                r=mid-1
        return mini