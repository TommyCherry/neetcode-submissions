from collections import deque
import heapq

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

            # release tasks whose cooldown expired
            while cooldown and cooldown[0][1] <= time:
                count, ready_time = cooldown.popleft()
                heapq.heappush(heap, count)

            if heap:
                # TODO: Execute the most frequent
                # available task.
                count = heapq.heappop(heap)
                count += 1

                # TODO: If it has remaining occurrences,
                if count:
                    cooldown.append((count, time + n + 1))

        return time

        