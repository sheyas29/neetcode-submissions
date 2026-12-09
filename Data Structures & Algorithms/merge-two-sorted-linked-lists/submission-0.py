# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        ans = ListNode()
        head = ans
        curr1 = list1
        curr2 = list2
        while curr1!=None and curr2!=None:
            if curr1.val <= curr2.val:
                temp = ListNode(curr1.val)
                ans.next = temp
                curr1 = curr1.next
                ans = ans.next
            elif curr1.val > curr2.val:
                temp = ListNode(curr2.val)
                ans.next = temp
                print(ans)
                curr2 = curr2.next
                ans = ans.next
        if curr1!=None:
            while curr1!=None:
                temp = ListNode(curr1.val)
                ans.next = temp
                curr1 = curr1.next
                ans = ans.next
        if curr2!=None:
            while curr2!=None:
                temp = ListNode(curr2.val)
                ans.next = temp
                curr2 = curr2.next
                ans = ans.next
        return head.next
        