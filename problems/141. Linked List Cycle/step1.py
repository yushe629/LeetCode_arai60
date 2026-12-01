# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        arrived_nodes = set()
        current_node = head

        while True:
            arrived_nodes.add(current_node.val)
            if head.next == None:
                return False
            current_node = head.next
            if head.val in arrived_nodes:
                return True






                

