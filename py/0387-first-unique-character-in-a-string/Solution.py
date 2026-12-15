class Solution:
    def firstUniqChar(self, s):
        d={}
        ret=0
        for i in s:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for j in d:
            if d[j]==1:
                ret+=1
                return s.index(j)
                break
        if ret==0:
            return -1
            