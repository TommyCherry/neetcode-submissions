class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap = []
        ans = []

        for r in range(len(nums)):
            heapq.heappush(heap, (-nums[r], r))

            if r < k - 1:
                continue

            l = r - k + 1

            # TODO: Remove outdated elements from the top
            while heap and heap[0][1] < l:
                heapq.heappop(heap)

            # TODO: Append the current maximum to ans
            ans.append(heap[0][0] * -1)

        return ans

