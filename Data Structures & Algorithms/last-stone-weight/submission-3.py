class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i in range(len(stones)):
            stones[i] = -stones[i]
        heapq.heapify(stones)
        while len(stones)>1:
            dest = (-heapq.heappop(stones))-(-heapq.heappop(stones))
            if dest>0:
                heapq.heappush(stones, -dest)
        return -heapq.heappop(stones) if stones else 0
