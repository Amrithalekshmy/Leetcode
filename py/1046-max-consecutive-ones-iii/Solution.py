class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left=0
        l=[]
        zeros = 0
        m=0
        for i in range(len(nums)):
            if nums[i]==1:
                m+=1
            else:
                l.append(m)
                m=0
        l.append(m)
        ans=0
        left=0
        total=0
        for right in range(len(l)):
            total+=l[right]
            zeros+=1 if right>left else 0
            while zeros>k:
                total-=l[left]
                left+=1
                zeros-=1
            ans = max(ans,total+zeros)

        return min(ans,len(nums))