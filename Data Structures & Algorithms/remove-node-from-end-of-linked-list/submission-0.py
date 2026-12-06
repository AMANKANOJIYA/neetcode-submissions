class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        first = head   
        nth = head
        while head:
            if n == -1:
                nth = nth.next
            else:
                n -= 1
            head = head.next

        if n == 0: 
            return first.next

        nth.next = nth.next.next  
        return first               