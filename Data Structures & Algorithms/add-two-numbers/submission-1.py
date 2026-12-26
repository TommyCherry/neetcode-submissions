# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        num1 = 0
        num2 = 0
        
        pow1 = 0
        pow2 = 0
        while l1 and l2:
            num1 += l1.val * 10 ** pow1
            num2 += l2.val * 10 ** pow2
            l1 = l1.next
            l2 = l2.next
            pow1 += 1
            pow2 += 1
        while l1:
            num1 += l1.val * 10 ** pow1
            l1 = l1.next
            pow1 += 1
        while l2:
            num2 += l2.val * 10 ** pow1
            l2 = l2.next
            pow2 += 1

        s = num1 + num2
        if s == 0:
            return ListNode(0)
            
        head = ListNode()
        curr = head

        while s:
            curr.next = ListNode(s % 10)
            curr = curr.next
            s //= 10
        
        return head.next
