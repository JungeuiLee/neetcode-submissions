class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        path = []
        res = []

        def back(i):
            if i == len(nums):
                res.append(path.copy())
                return
            
            path.append(nums[i])
            back(i+1)
            
            path.pop()
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            back(i+1)
        
        nums.sort()
        back(0)

        return res