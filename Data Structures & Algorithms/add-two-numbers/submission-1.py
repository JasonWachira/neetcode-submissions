# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        def add(list1, list2, carry):
            if not list1 and not list2 and carry == 0:
                return None
            v1 = list1.val if list1 else 0
            v2 = list2.val if list2 else 0

            carry, val = divmod(v1+v2+carry, 10)
            next_node = add(
                list1.next if list1 else None,
                list2.next if list2 else None,
                carry
            )
            return ListNode(val, next_node)
        return add(l1, l2,0)
        