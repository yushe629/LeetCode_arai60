class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev_node = None
        middle_node = head

        while middle_node is not None:
            next_node = middle_node.next
            middle_node.next = prev_node

            prev_node = middle_node
            middle_node = next_node

        return prev_node
