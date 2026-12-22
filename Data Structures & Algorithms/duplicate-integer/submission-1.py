class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        mappp = {}
        for x in nums:
            if x in mappp:
                return True
            mappp[x] = True
        return False
