# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        s, f = head, head.next
        # 1 - 2 - | 3 - 4
        # 1 - 2 - 3 - | 4 - 5
        while f and f.next:
            s = s.next
            f = f.next.next # f ends at either the last node or after last node (null)

        nxt = s.next
        prev = s.next = None
        s = nxt
        while s:
            nxt = s.next
            s.next = prev
            prev = s
            s = nxt

        # prev is now the tail and the 2nd half is reversed
        # first -> ... | ... <- second
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            second = tmp2
            first = tmp1



        