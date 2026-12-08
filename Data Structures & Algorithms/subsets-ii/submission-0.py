class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()

        def dfs(index, path):
            if index == len(nums):
                result.append(path[:])
                return

            # include nums[index]
            path.append(nums[index])
            dfs(index+1, path)
            
            #exclude nums[index]
            path.pop()
            
            next_index = index
            while next_index + 1 < len(nums) and nums[next_index] == nums[next_index+1]:
                next_index += 1

            dfs(next_index+1, path)

        dfs(0, [])
        return result

