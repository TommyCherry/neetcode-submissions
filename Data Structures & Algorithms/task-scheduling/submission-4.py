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
            
            time += 1
            # freq = [-2]
            # queue = [[-1, 3]]
            # 
            # freq = []
            # queue = [[-1, 3], [-1, 4]], t = 2
            # t = 3
            # 
        return time