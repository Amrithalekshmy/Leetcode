class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        l=0
        r=0
        lis=[]
        while r<len(t) and l<len(s):
            if s[l]==t[r]:
                lis.append(r)
                l+=1
                
            r+=1
        return len(s)==len(lis)