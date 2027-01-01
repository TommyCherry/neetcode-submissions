# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy
        
        tail.next = head
        
        while True:
            group_start = tail.next
            tracker = tail
            curr = tail.next
            
            for _ in range(k):
                tracker = tracker.next
                if not tracker:
                    break
            
            if tracker:
                prev = tail
                curr = tail.next
                for _ in range(k):
                    temp = curr.next
                    curr.next = prev
                    prev = curr
                    curr = temp
            
                tail.next = prev
                group_start.next = curr
                tail = group_start
            
            else:
                tail.next = group_start
                break

        return dummy.next  