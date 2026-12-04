class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        times = [0] * (len(cost) + 2)
        for i in range(len(cost)):
            times[i+2] = min(times[i], times[i+1]) + cost[i]
        return min(times[-1], times[-2])

        