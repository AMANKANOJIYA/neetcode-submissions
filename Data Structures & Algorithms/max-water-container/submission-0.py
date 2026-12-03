class Solution:
    def maxArea(self, heights: List[int]) -> int:
        x = 0
        y = len(heights)-1
        maxn = 0
        while x<y:
            maxi = (y-x)*min(heights[x],heights[y])
            maxn = max(maxn,maxi)
            if heights[x] <= heights[y]:
                x+=1
            else:
                y-=1
        return maxn 