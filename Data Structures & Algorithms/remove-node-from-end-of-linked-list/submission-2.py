# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        k = 0
        curr = head

        while curr:
            k += 1
            curr = curr.next
        
        if k == 1:
            return None
        if k == n:
            head = head.next
            return head

        curr = head
        for i in range(k - n - 1):
            curr = curr.next
        
        curr.next = curr.next.next
        
        return head