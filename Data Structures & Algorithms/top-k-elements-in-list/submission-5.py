class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        NUMS = len(nums)
        occurrences = [[] for _ in range(NUMS + 1)]

        freq = {}
        for n in nums:
            freq[n] = freq.get(n, 0) + 1
        
        for num, f in freq.items():
            occurrences[f].append(num)
        
        ans = []
        for i in range(NUMS, -1, -1):
            for num in occurrences[i]:
                ans.append(num)
            k -= len(occurrences[i])
            if k == 0:
                break
        return ans