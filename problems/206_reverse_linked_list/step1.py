# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:

        if head is None:
            return None


        nodes = []
        node = head

        while node is not None:
            nodes.append(node)
            node = node.next

        new_head = ListNode(val = nodes.pop().val, next = None)
        reverse_node = new_head

        while nodes:
            new_node = ListNode(val = nodes.pop().val, next = None)
            reverse_node.next = new_node
            reverse_node = new_node

        return new_head
