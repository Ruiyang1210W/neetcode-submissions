class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        def dfs(index, path):
            if index == len(nums):
                result.append(path[:])
                return
            
            # include nums[index]
            path.append(nums[index])
            dfs(index + 1, path)

            # exclude nums[index]
            path.pop()
            dfs(index + 1, path)

        dfs(0, [])
        return result

