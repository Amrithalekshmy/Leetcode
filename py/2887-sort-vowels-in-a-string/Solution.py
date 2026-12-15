class Solution:
    def sortVowels(self, s: str) -> str:
        vowels = set("aeiouAEIOU")
        sorted_vowels = sorted(ch for ch in s if ch in vowels)
        res = []
        idx = 0
        for ch in s:
            if ch in vowels:
                res.append(sorted_vowels[idx])
                idx += 1
            else:
                res.append(ch)

        return "".join(res)