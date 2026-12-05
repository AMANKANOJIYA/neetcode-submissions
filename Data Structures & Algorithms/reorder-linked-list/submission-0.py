class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        first = head

        while first and first.next and first.next.next:
            prev, tail = first, first.next
            while tail.next:
                prev, tail = tail, tail.next

            prev.next = None         
            tail.next = first.next   
            first.next = tail         
            first = tail.next        