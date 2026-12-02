class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        path = []
        result = []

        def back(i):
            if sum(path) == target:
                result.append(path.copy())
                return
            if i == len(nums) or sum(path) > target:
                return
            
            path.append(nums[i])
            back(i)

            path.pop()
            back(i+1)

        back(0)
        return result