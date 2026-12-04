class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow, fast = 0, 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        first, second = 0, slow
        while first != second:
            first = nums[first]
            second = nums[second]
        return first
        