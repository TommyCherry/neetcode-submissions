import heapq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        min_times = [float("inf")] * (n + 1) # 1-indexing
        min_times[k] = 0

        adj = [[] for _ in range(n + 1)]
        
        for u, v, t in times:
            adj[u].append([v, t])

        heap = [(0, k)]
        
        while heap:
            time, node = heapq.heappop(heap)

            if time > min_times[node]:
                continue

            for v, t in adj[node]:
                if min_times[v] > time + t:
                    min_times[v] = time + t
                    heapq.heappush(heap, (time + t, v))
        
        max_time = max(min_times[1:])
        return max_time if max_time != float("inf") else -1