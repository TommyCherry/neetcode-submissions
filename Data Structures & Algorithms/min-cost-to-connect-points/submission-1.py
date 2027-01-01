import heapq
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        def dist(point1, point2):
            return abs(point1[0] - point2[0]) + abs(point1[1] - point2[1])
        points = [tuple(p) for p in points]
        ans = 0
        heap = [(0, points[0])]
        visited = set()

        while len(visited) < len(points):
            distance, point = heapq.heappop(heap)
            if point in visited:
                continue
            
            visited.add(point)
            ans += distance

            for p in points:
                if p in visited:
                    continue
                heapq.heappush(heap, (dist(point, p), p))
        
        return ans