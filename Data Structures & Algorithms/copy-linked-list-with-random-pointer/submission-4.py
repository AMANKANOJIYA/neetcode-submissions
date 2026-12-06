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
        cum = head
        while cum:
            newN = Node(cum.val, cum.next)
            cum.next = newN
            cum = newN.next
        cum = head
        while cum:
            if cum.random:
                cum.next.random = cum.random.next
            cum = cum.next.next
        new_head = head.next
        cum = head
        while cum:
            copy = cum.next
            nxt = copy.next
            cum.next = nxt                  
            copy.next = nxt.next if nxt else None
            cum = nxt

        return new_head
