class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        n= len(stones)
        maxstone = [0]*n
        for i in range(n):
            maxstone[i] = -stones[i]
        heapq.heapify(maxstone)
        while len(maxstone)>1:
            print(maxstone)
            y = -heapq.heappop(maxstone)
            x = -heapq.heappop(maxstone)
            print(x,y)
            dest = y-x
            if dest>0:
                heapq.heappush(maxstone, -dest)
            print(maxstone)
        if len(maxstone):
            return -heapq.heappop(maxstone)
        else: 
            return 0 
