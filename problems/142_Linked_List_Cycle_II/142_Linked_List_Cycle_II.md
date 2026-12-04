# 142. Linked List Cycle II
連結リストがループをもつ場合のノードを返すとよいみたい
とりあえず、Map<Node, index>みたいなのを素朴に考えたが、
ノードを返せばいいので、`Set<Node>` として、ステップごとに判定すれば良さそう



空間計算量 O(1)で解くのは、速い遅い遷移で追い越し判定するやりかただと難しそうに見えたので、これは解答を見る

```python
class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        set_of_node = set()
        current_node = head

        while not current_node in set_of_node:
            if current_node.next is None:
                return None
            set_of_node.add(current_node)
            current_node = current_node.next

        return current_node
```

`head = []` の場合に、初手で処理ができずエラーになった
安直にやれば、初手でコーナーケースを処理すればいいが index=0 から同じ処理のほうが見通しがよさそう

最終版は`step1.py`

