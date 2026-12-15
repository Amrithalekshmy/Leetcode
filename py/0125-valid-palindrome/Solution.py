class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        for i in s:
            if i.isalpha()==False and i.isnumeric()==False:
                s=s.replace(i,'')
        return s==s[::-1]