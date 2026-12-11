# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head is None or head.next is None or k == 0:
            return head
        dummy = ListNode(0,head)
        c = 1
        while head and head.next != None:
            c += 1
            head = head.next
        print(c)
        head.next = dummy.next
        t = dummy.next
        for i in range(0,c-(k%c)):
            t = t.next
        fin = t
        for _ in range(0,c-1):
            t = t.next
        t.next = None
        return fin

