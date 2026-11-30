# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head = ListNode()
        cur = head
        pt1 = l1
        pt2 = l2
        
        carry = 0
        while pt1 and pt2:
            value = pt1.val + pt2.val + carry
            new_node = ListNode()
            cur.next = new_node
            if value >= 10:
                carry = 1
                value = value - 10
            else:
                carry = 0
                
            new_node.val = value
            cur = cur.next
            pt1 = pt1.next 
            pt2 = pt2.next
        
        while pt1:
            new_node = ListNode()
            cur.next = new_node
            value = pt1.val + carry
            if value >= 10:
                value = value - 10
                carry = 1
            else:
                carry = 0
            new_node.val = value
            cur = cur.next
            pt1 = pt1.next

        while pt2:
            new_node = ListNode()
            cur.next = new_node
            value = pt2.val + carry
            if value >= 10:
                value = value - 10
                carry = 1
            else:
                carry = 0
            new_node.val = value
            cur = cur.next
            pt2 = pt2.next
        
        if carry:
            cur.next = ListNode(carry)

        return head.next

