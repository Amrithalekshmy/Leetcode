class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        d={}
        sum=0
        for i in range(len(word)):
            if word[i] in chars:
                ch=d.get(word[i],0)
                if ch<limits[chars.index(word[i])]:
                    d[word[i]]=ch+1
        for i in d:
            sum+=d[i]      
        return sum