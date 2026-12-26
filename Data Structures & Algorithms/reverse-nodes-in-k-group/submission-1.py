# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy
        curr = head

        while curr:
            check = curr
            
            for _ in range(k):
                if not check:
                    return dummy.next
                check = check.next
            
            group_start = curr
            prev = check

            for _ in range(k):
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            
            tail.next = prev
            tail = group_start
        
        return dummy.next