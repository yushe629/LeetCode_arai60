# 206. reverse linked list

## Step 1

順にスタックに入れて、最後にいれたものから順にリンクを張っていけば逆順になりそう

recursive に書くなら、先頭と、以降が反転済みのリストがあるとして、それを末尾につける形になるか。

メモリのことが気になった。関数呼出はしたものの、代入されない場合は、リストのメモリは開放されるのだろうか。

とりあえず、すなおに stack & 非破壊で書いてみる
```python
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
```

recursive な例。
```python
class Solution:
    def reverseListWithTail(self, head: ListNode) -> tuple[ListNode, ListNode]:
        
        if head.next is None:
            return head, head

        new_head, tail = self.reverseListWithTail(head.next)

        tail.next = head
        # ここで、head の参照を切り忘れると循環参照する
        head.next = None
        
        return new_head, head

    def reverseList(self, head: ListNode | None) -> ListNode | None:

        if head is None:
            return None

        reversed_list, _ = self.reverseListWithTail(head)

        return reversed_list
```

