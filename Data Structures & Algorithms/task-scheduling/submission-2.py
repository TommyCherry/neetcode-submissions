import heapq
from collections import deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = [0] * 26

        for t in tasks:
            freq[ord(t) - ord("A")] += 1
        
        heap = [-f for f in freq if f > 0]
        heapq.heapify(heap)

        cooldown = deque()

        time = 0

        while heap or cooldown:
            time += 1

            while cooldown and cooldown[0][1] <= time:
                count, ready_time = cooldown.popleft()
                heapq.heappush(heap, count)
            
            if heap:
                count = heapq.heappop(heap)
                count += 1
                
                if count:
                    cooldown.append((count, n + time + 1))
        return time