class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        cnt=0
        sumi=0
        d={0:1}
        for i in nums:
            sumi+=i
            if sumi-k in d:
                cnt+=d[sumi-k]
            d[sumi]=d.get(sumi,0)+1
        return cnt
