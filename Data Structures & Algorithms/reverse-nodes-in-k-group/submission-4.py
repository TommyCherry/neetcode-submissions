# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        tail = dummy
        
        while True:
            tracker = tail
            
            for _ in range(k):
                tracker = tracker.next
                if not tracker:
                    return dummy.next

            group_start = tail.next
            curr = group_start
            prev = tracker.next
            
            for _ in range(k):
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
        
            tail.next = prev
            group_start.next = curr
            tail = group_start


        return dummy.next  