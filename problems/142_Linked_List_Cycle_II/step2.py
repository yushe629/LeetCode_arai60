# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = head
        fast = head
        matched_node = None

        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

            if slow is fast:
                matched_node = slow
                break

        if matched_node is None:
            return None
        else:
            from_head_node = head
            from_matched_node = matched_node
            
            while True:
                if from_head_node == from_matched_node:
                    return from_head_node
                from_head_node = from_head_node.next
                from_matched_node = from_matched_node.next

