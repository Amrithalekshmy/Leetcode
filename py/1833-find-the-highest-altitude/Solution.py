class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        maxi=0
        cnt=0
        for i in range(len(gain)):
            cnt+=gain[i]
            maxi=max(cnt,maxi)
        return maxi