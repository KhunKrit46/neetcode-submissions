# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not (list1 or list2):
            return None
        if not list1:
            return list2
        if not list2:
            return list1
            
        curr1, curr2, head = list1, list2, None
        if curr1.val <= curr2.val:
            head = ListNode(curr1.val, None)
            curr1 = curr1.next
        else:
            head = ListNode(curr2.val, None)
            curr2 = curr2.next
        new = head
        while curr1 and curr2:
            if curr1.val <= curr2.val:
                new.next = curr1
                new = new.next
                curr1 = curr1.next
            else:
                new.next = curr2
                new = new.next
                curr2 = curr2.next
        if curr1:
            new.next = curr1
        else:
            new.next = curr2
        return head

        