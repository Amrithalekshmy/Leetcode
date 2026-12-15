class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        if len(s)<=k:
            return s[::-1]
        num=0
        s=list(s)
        while num<=len(s):
            l=num
            r = min(l+k-1,len(s)-1)
            while l<r:
                s[l],s[r]=s[r],s[l]
                l+=1
                r-=1
            num+=(2*k)
        s="".join(s)
        return s