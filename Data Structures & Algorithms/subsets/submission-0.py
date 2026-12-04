class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        output = []
        cur = []
        def dfs(i):
            if i >= len(nums):
                output.append(cur.copy())
                return
            # Take nums[i]
            cur.append(nums[i])
            dfs(i+1)
            # Skip nums[i]
            cur.pop()
            dfs(i+1)
        dfs(0)
        return output
            
        