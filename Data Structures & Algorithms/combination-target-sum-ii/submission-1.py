class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        candidates.sort()
        def backtrack(start, combo, curr_target):
            
            if curr_target == 0:
                result.append(list(combo))
                return
            
            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                
                curr = candidates[i]
                if candidates[i] > curr_target:
                    return
                combo.append(curr)
                backtrack(i + 1, combo, curr_target - curr)
                combo.pop()
            return

        backtrack(0, [], target)
        return result