class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev_node = None
        node = head

        while node is not None:
            next_node = node.next
            node.next = prev_node

            prev_node = node
            node = next_node

        return prev_node
