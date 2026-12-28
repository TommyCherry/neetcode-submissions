class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = [[]]

        for num in nums:
            temp = []
            for p in ans:
                for i in range(len(p)):
                    permutation = p[:i] + [num] + p[i:]
                    temp.append(permutation)
                temp.append(p + [num])
            ans = temp
        
        return ans