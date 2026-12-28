class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        d={}
        l=0
        r=0
        for i in range(len(arr)):
            ch=d.get(arr[i],0)+1
            d[arr[i]]=ch
        d=list(d.values())
        while r <len(d):
            if l!=r and d[l]==d[r]:
                return False
            l+=1
            if l>=len(d):
                l=0
                r+=1
        return True
            

            
            