class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        perm = []
        used = set()

        def dfs():
            # Base case: permutation is complete
            if len(perm) == len(nums):
                ans.append(perm.copy())
                return

            for num in nums:
                if num in used:
                    continue

                # TODO: Add num to perm and used
                perm.append(num)
                used.add(num)

                # TODO: Recursively explore
                dfs()

                # TODO: Undo both changes (backtrack)
                used.remove(num)
                perm.pop()
        dfs()
        
        return ans