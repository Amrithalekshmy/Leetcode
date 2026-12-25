class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = set("aeiou")
        cnt = sum(1 for ch in s[:k] if ch in vowels)
        maxi = cnt
        for i in range(k, len(s)):
            if s[i] in vowels:
                cnt += 1
            if s[i - k] in vowels:
                cnt -= 1
            if cnt > maxi:
                maxi = cnt
        return maxi