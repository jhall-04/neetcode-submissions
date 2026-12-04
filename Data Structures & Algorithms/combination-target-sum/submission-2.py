class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        output = []
        vals = []
        def dfs(idx, total):
            if total == target:
                output.append(vals.copy())
                return
            if idx >= len(nums) or total > target:
                return
            # Take the same value again
            vals.append(nums[idx])
            dfs(idx, total + nums[idx])
            # Take the next value
            vals.pop()
            dfs(idx+1, total)
            
        dfs(0, 0)
        return [list(a) for a in output]
            


        