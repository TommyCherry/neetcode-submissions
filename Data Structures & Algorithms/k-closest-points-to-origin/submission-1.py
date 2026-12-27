import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []

        for i in range(len(points)):
            x, y = points[i]
            heapq.heappush(heap, (-(x ** 2) -(y ** 2), x, y)) 

            if len(heap) > k:
                heapq.heappop(heap)
            
        return [[x, y] for _, x, y in heap]