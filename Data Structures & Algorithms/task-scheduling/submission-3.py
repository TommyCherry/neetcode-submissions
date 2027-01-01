import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = [0] * 26
        for t in tasks:
            freq[ord(t) - ord("A")] += 1
        
        m = max(freq)
        max_freq_count = freq.count(m)
        return max(len(tasks), (n + 1) * (m - 1) + max_freq_count)
        queue = deque()
        stack = []