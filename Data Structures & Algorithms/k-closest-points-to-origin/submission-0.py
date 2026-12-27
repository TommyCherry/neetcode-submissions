import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []

        for i in range(len(points)):
            x, y = points[i]
            heapq.heappush(heap, (-(x ** 2) -(y ** 2), x, y)) 

            if len(heap) > k:
                heapq.heappop(heap)
            
        ans = []
        for _ in range(k):
            point = heapq.heappop(heap)
            ans.append([point[1], point[2]])
        return ans