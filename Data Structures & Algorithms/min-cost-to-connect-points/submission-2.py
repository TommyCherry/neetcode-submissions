import heapq
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        def dist(point1, point2):
            return abs(point1[0] - point2[0]) + abs(point1[1] - point2[1])
        
        points = [tuple(p) for p in points]
        min_dists = [float("inf")] * len(points)
        min_dists[0] = 0
        
        visited = set()
        ans = 0

        for _ in range(n):
            # 1. Find unvisited index i with smallest min_dists[i]
            i = -1
            
            for p in range(n):
                if p not in visited:
                    if i == -1 or min_dists[p] < min_dists[i]:
                        i = p

            # 2. Mark i as visited and add its cost to ans
            visited.add(i)
            ans += min_dists[i]

            # 3. Update min_dists for all unvisited points
            for p in range(n):
                if p not in visited:
                    min_dists[p] = min(min_dists[p], dist(points[i], points[p]))

        return ans