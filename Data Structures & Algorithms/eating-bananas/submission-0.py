import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        slow, fast = 1, max(piles)
        best = float('inf')
        while slow <= fast:
            rate = slow + (fast - slow) // 2
            time = sum([math.ceil(food / rate) for food in piles])
            if time <= h:
                best = min(best, rate)
                fast = rate - 1
            elif time > h:
                slow = rate + 1
        return best