class Solution:
    def canThreePartsEqualSum(self, arr: list[int]) -> bool:
        tot=sum(arr)
        currsum=0
        cnt=0
        if tot%3!=0:
            return False
        for i in range(len(arr)):
            currsum+=arr[i]
            
            if currsum==tot//3:
                currsum=0
                cnt+=1        
                if(cnt==3):
                    return True
        return False 
            
        