class Solution:
    def trap(self, height: List[int]) -> int:
        max_l = [0] * len(height)
        max_r = [0] * len(height)
        total = 0
        l = 1
        r = -2
        while l < len(height):
            max_l[l] = max(height[l-1], max_l[l-1])
            max_r[r] = max(height[r+1], max_r[r+1])
            l += 1
            r -= 1
        for i in range(len(height)):
            total += max(0, min(max_l[i], max_r[i]) - height[i])
        return total