class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        nums = sorted(candidates)
        path = []
        result = []

        def back(i):
            if sum(path) == target:
                result.append(path.copy())
                return
            if i == len(candidates) or sum(path) > target:
                return

            path.append(nums[i])
            back(i+1)

            path.pop()
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            back(i+1)

        back(0)
        return result