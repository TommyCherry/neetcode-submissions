# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode()
        curr = dummy
        carry = 0

        while l1 or l2 or carry:
            # TODO: Get each digit (0 if node doesn't exist)
            digit1 = l1.val if l1 else 0
            digit2 = l2.val if l2 else 0
            # TODO: Calculate total, carry, and new digit
            total = digit1 + digit2 + carry
            carry, digit = divmod(total, 10)

            # TODO: Append new node
            curr.next = ListNode(digit)
            curr = curr.next

            # TODO: Advance l1 and l2 if possible
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return dummy.next