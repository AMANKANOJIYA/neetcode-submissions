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
        if not head:
            return None
        save = head
        x = {}
        while head:
            x[head] = Node(head.val)
            head = head.next
        head = save
        while head:
            x[head].next = x.get(head.next)
            x[head].random = x.get(head.random)
            head = head.next
        return x[save]