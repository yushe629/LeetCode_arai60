# 142. Linked List Cycle II
[Linked List Cycle II - LeetCode](https://leetcode.com/problems/linked-list-cycle-ii/)

[Markdown のプレビュー](https://github.com/yushe629/LeetCode_arai60/blob/142_Linked_List_Cycle_II/problems/142_Linked_List_Cycle_II/142_Linked_List_Cycle_II.md)

## Step1

連結リストがループをもつ場合のノードを返すとよいみたい

とりあえず、Map<Node, index>みたいなのを素朴に考えたが、
ノードを返せばいいので、`Set<ListNode>` として、ステップごとに判定すれば良さそう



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

## Step2

ほかのひとの実装を読んだり、[前問](https://github.com/yushe629/LeetCode_arai60/pull/1)のレビューを受けたりした。

### 参考にさせていただいた PR
[142. Linked List Cycle II by Kenyan822 · Pull Request #2 · Kenyan822/leetcode](https://github.com/Kenyan822/leetcode/pull/2)
[Add 0142 Linked List Cycle II by officermushroom-dotcom · Pull Request #8 · officermushroom-dotcom/leetcode\_practice](https://github.com/officermushroom-dotcom/leetcode_practice/pull/8)
[142.linked list cycle 2 by Tarec39 · Pull Request #2 · Tarec39/LeetCode\_arai60](https://github.com/Tarec39/LeetCode_arai60/pull/2)
[142\_LinkedListCycleII by KaoKao1233 · Pull Request #2 · KaoKao1233/LeetCodeArai60](https://github.com/KaoKao1233/LeetCodeArai60/pull/2)

参考:
[コーディング練習会典型コメント集(一般社団法人ソフトウェアエンジニアリング協会) - Google ドキュメント](https://docs.google.com/document/d/11HV35ADPo9QxJOpJQ24FcZvtvioli770WWdZZDaLOfg/edit?tab=t.0#heading=h.5h10o8wgz7ah)


### set を使った解法
いろいろな場所で言及されている通り、後述の Floyd の循環検出法ではなく、Set で重複検出をするやり方のほうが業務では好まれるように思う。
空間計算量は劣るものの、可読性が高いため、メモリの制約がなければ、こちらを選択するとよいはず。


```python
class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        arrived_nodes = set()
        node = head

        while node is not None:
            if node in arrived_nodes:
                return node
            arrived_nodes.add(node)
            node = node.next
        return None
```

step1 では`while not node in arrived_nodes`としていたが、終端に至るまでは回し続ける、のほうが読みやすいように思う。


### 余談: Floyd の循環検出法によるループ開始点の特定
他の人のとりくみを見ていて気になったので、深堀り。
そもそも認知度が高いアルゴリズムではないので、あくまで余談。

やっていることは以下の 2 つ。

1. 1 つずつノードを進むポインタ(slow), 2 つずつノードを進むポインタ(fast)を用意し、一致するか端に到達するまですすめる。
ここで端に進んだ場合は、ループなし。一致した場合は、2.に進む。

2. 一致した場合、一致したノードからひとつずつ進むポインタと、リスト開始点からひとつずつ進むポインタを用意して進める。
この結果、一致した点がループの入り口ノードになる。

```python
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

```


### 一致した点から再度進めるとループ入口が特定できることについて
ループ自体の検出には納得しているものの、ループ入口を特定できることについて納得の行く説明を見つけられなかったので、自分なりに整理してみる。

ループがあることを前提として、開始ノードを`A`, ループ入口ノードを`B`, slow, fast が一致するノードを`C`とする。
このとき、これらのノード間の移動にかかるステップを以下のようにおく

`A -> B`: `x`

`B -> C`: `y`

`C -> B`: `z` 

ここで、`L = y + z`と置くと、`x`は 0 以上の整数、`L`は 1 以上の整数である。

(`B` と `C` が一致する時は、`y = L`, `z = 0`と便宜的に置く)

このとき、slow, fast が一致するまでに移動したステップ数について、`L`を法として、以下のように書ける。
(以下は TeX。\equiv は合同記号)

$$
2(x + y) \equiv x + y \pmod{L}
$$

整理して

$$
x \equiv -y \equiv z \pmod{L}
$$

と整理できる。すなわち、`A`から`B`までのステップ数は、`C`から` B`までの移動と、ループを 0 回以上巡回したステップ数に一致する

よって、`A`, `C`から 1 ステップずつ同時に進めると、`B`で一致することが示された。

## Step3

日をあけて実施
```python
class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        arrived_nodes = set()
        node = head

        while node is not None:
            if node in arrived_nodes:
                return node

            arrived_nodes.add(node)
            node = node.next

        return None
```
