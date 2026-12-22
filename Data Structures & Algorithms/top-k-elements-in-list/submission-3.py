class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for n in nums:
            freq[n] = freq.get(n, 0) + 1
        buckets = [[] for _ in range(len(nums) + 1)]
        for n, f in freq.items():
            buckets[f].append(n)
        ans = []
        i = len(nums)
        for b in reversed(buckets):
            ans.extend(b)
            if len(ans) == k:
                return ans
