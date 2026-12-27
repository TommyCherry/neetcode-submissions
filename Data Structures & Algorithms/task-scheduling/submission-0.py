import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = [0] * 26

        for t in tasks:
            freq[ord(t) - ord("A")] += 1
        
        f = max(freq)
        m = freq.count(f)

        return max(len(tasks), (f - 1)*(n + 1) + m)

        


