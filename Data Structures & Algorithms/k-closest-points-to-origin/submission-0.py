class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        res = []
        dis = []
        for i in points:
            distance = ((i[0] - 0)**2 + (i[1] - 0)**2)**0.5
            heapq.heappush(dis, (distance, i))
        while k:
            res.append(heapq.heappop(dis)[-1])
            k-=1
        
        return res