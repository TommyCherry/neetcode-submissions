class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = [[]]

        for num in nums:
            temp = []
            
            for p in ans:
                for i in range(len(p) + 1):
                    permutation = p[:i] + [num] + p[i:]
                    temp.append(permutation)
            
            ans = temp
        
        return ans