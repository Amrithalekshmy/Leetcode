class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen:set[str]=set()
        left=0
        maxl=0
        for right,ch in enumerate(s):
            while ch in seen:
                seen.remove(s[left])
                left+=1
            seen.add(ch)
            maxl=max(maxl,right-left+1)
        return maxl          