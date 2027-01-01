import heapq
from collections import deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = [0] * 26
        for t in tasks:
            freq[ord(t) - ord("A")] += 1
        
        freq = [-f for f in freq if f > 0]
        # -3 -1 -1 0 0 0 0
        heapq.heapify(freq)
        
        queue = deque()

        time = 0

        while freq or queue:
            while queue and queue[0][1] <= time:
                heapq.heappush(freq, queue.popleft()[0])
            
            if freq:
                remaining = heapq.heappop(freq)
                remaining += 1

                if remaining:
                    ready_time = time + n + 1
                    queue.append([remaining, ready_time])
            
            if queue and not freq:
                time = queue[0][1]
            else:
                time += 1
                
        return time