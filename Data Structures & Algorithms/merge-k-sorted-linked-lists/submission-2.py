# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        l = len(lists)
        
        while l > 1:
            merged = []
            if l % 2:
                merged.append(lists[0])
            for i in range(l % 2, l - 1, 2):
                merged.append(self.merge2Lists(lists[i], lists[i + 1]))
                l -= 1
            lists = merged
        
        return lists[0] if lists else None
    
    def merge2Lists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy

        while list1 and list2:
            if list1.val < list2.val:
                curr.next = list1
                list1 = list1.next
                curr = curr.next
            else:
                curr.next = list2
                list2 = list2.next
                curr = curr.next
        if list1:
            curr.next = list1
        if list2:
            curr.next = list2
        
        return dummy.next