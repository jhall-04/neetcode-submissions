"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        seen = {None: None}
        cur = head
        while cur:
            seen[cur] = Node(cur.val)
            cur = cur.next
        cur = head
        while cur:
            cpy = seen[cur]
            cpy.next = seen[cur.next]
            cpy.random = seen[cur.random]
            cur = cur.next
        return seen[head]

        