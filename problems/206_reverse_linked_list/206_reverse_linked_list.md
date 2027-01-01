# 206. reverse linked list

## Step 1

順にスタックに入れて、最後にいれたものから順にリンクを張っていけば逆順になりそう

recursive に書くなら、先頭と、以降が反転済みのリストがあるとして、それを末尾につける形になるか。

メモリのことが気になった。関数呼出はしたものの、代入されない場合は、リストのメモリは開放されるのだろうか。

とりあえず、素直に stack & 非破壊で書いてみる
### stack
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

### recursive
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

※ (Step2 で読み返しているときに追記) reverseList 側で`head is None`のケースを処理しているが、`reverseListWithTail`内で処理するほうが、責任分界の観点で良さそう

## Step 2

### recursive
再帰は末尾ノードを与えなくても解ける
2 番目以降を反転しても、先頭ノードは末尾に移動した 2 番目のノードを参照しているので、そのまま`next`を書き換えることができる

再帰で書く場合、深さの限界に注意する
* 参考: https://docs.google.com/document/d/11HV35ADPo9QxJOpJQ24FcZvtvioli770WWdZZDaLOfg/edit?tab=t.0#heading=h.uvguf4c3q02d

```python
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:

        if head is None or head.next is None:
            return head

        new_head = self.reverseList(head.next)

        head.next.next = head
        head.next = None

        return new_head
```

ただし、コーディングテストなどでは、綺麗に最適化することより,step1 のように素直に末尾を渡すほうが時間を無駄にしないのでは？というコメントも見かけた。
* 参考: https://github.com/mt2324/leetcode/pull/9/changes#diff-3361b40e49b9354575e6b454242382c9653822c01c3eba467eb2795624a10dc9R115


### iterative
そもそも stack をつかわなくてもいい。前から順にポインタを書きかえていく
(あたらしくノードを生成するなら、非破壊的にも書ける)

```python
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
```

stack をつかうか、前から順に張り替えていく(iterative)か、という 2 パターンを考えたとき、stack はメモリをつかうが、別に早くなるわけでもない。
非破壊の条件でも、iterative な実装で書けるし、こちらでいいのかな、と。

ちょうどこちらのコメント(https://github.com/Udomomo/arai60/pull/10/changes#r4910825272) でも議論されていた。

step3 では、iterative, recursive でそれぞれ書いてみる

## Step3

### recursive
```python
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:

        if head is None or head.next is None:
            return head

        new_head = self.reverseList(head.next)
        head.next.next = head
        head.next = None

        return new_head
```

### iterative
```python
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
```


