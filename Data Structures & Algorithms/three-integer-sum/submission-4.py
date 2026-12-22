class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        combos = set()
        N = len(nums)
        
        for i in range(N - 2):
            target = -nums[i]
            j = i + 1
            k = N - 1
            
            while j < k:
                while j < k and nums[j] + nums[k] > target:
                    k -= 1
                
                while j < k and nums[j] + nums[k] < target:
                    j += 1
                
                if j < k and nums[j] + nums[k] == target:
                    combos.add((nums[i], nums[j], nums[k]))
                    j += 1
                    k -= 1
                
        return [list(combo) for combo in combos]
        

