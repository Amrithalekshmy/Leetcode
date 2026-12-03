class Solution:
    def maxArea(self, height: list[int]) -> int:
        in1=0
        in2=len(height)-1
        max1=0
        while in1<in2:
            curr=(min(height[in1],height[in2])*(in2-in1))
            max1=max(max1,curr)
            if height[in1] < height[in2]:
                in1 += 1
            else:
                in2 -= 1
        return max1