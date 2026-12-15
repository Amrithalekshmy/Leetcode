class Solution:
    def reverseVowels(self, s: str) -> str:
        l=0
        r=len(s)-1
        s=list(s)
        while l<r:
            if (s[l] in ['a','e','i','o','u','A','E','I','O','U']) and (s[r] in ['a','e','i','o','u','A','E','I','O','U']):
                s[l],s[r]=s[r],s[l]
                l+=1
                r-=1
            elif s[l] not in ['a','e','i','o','u','A','E','I','O','U']:
                l+=1
            else:
                r-=1
        s="".join(s)
        return s
