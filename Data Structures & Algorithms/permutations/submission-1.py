class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        path = []
        result = []

        def back(i):
            if len(path) == len(nums):
                result.append(path.copy())
                return

            if i == len(nums):
                return

            for num in nums:
                if num in path:
                    continue
                
                path.append(num)
                back(i+1)

                path.pop()


        back(0)
        return result