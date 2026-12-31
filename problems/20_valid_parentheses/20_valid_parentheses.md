# 20. Valid Parentheses

## Step1

LIFO の Stack を作って、対応するブラケットか判定して、一致しなければ false,
最後に残っていたら False でよさそうだな、と思った

```python
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for char in s:
            if char == '(' or char == '[' or char == '{':
                stack.append(char)
            else:
                if len(stack) == 0:
                    return False

                last_char = stack.pop()

                if char == ')' and last_char != '(':
                    return False
                elif char == ']' and last_char != '[':
                    return False
                elif char == '}' and last_char != '{':
                    return False

        if len(stack) != 0:
            return False

        return True
```


素直に、pop して、直近のものと相殺できるかで判定する。
')', ']', '}'で始まるケースを見られていなかったので、len(stack)が 0 ならそのまま false を返すようにした

もうちょっとブラケットの対応関係を見通し良くして、if 文を分かりやすくしたい

## Step2
条件分岐や明々を中心にほかの PR を見てみる

### 参考にさせていただいた PR
* [20.valid\_parentheses by ashgit-boop · Pull Request #5 · ashgit-boop/leetcode\_review](https://github.com/ashgit-boop/leetcode_review/pull/5)
* [20 valid parentheses by MA-yo-TA · Pull Request #7 · MA-yo-TA/leetcode](https://github.com/MA-yo-TA/leetcode/pull/7)
* [20. Valid Parentheses by silby72 · Pull Request #5 · silby72/LeetCode\_arai60](https://github.com/silby72/LeetCode_arai60/pull/5)
* https://github.com/tamagoyaki-chiu/LeetCode-Practice/pull/11/changes#diff-9a158805e1e5810ccbec33f4eb34949765d0d751ae132a12107be09a6cfd9401R82
(), [],{}を消していく解法がわかりやすいなと思った。(n 回探索しないといけないが)

* ブラケットは以下のような表現をすると、見通しがよくなりそうだった
```python
pairs = {
    ")": "("
    "]": "["
    "}": "{"
}
```


### 回答

```python
class Solution:
    def isValid(self, s: str) -> bool:
        unmatched_brackets = []
        bracket_pairs = { ')': '(', '}': '{', ']': '[' }

        opening_brackets = bracket_pairs.values()
        closing_brackets = bracket_pairs.keys()

        for char in s:
            if char in opening_brackets:
                unmatched_brackets.append(char)
            elif char in closing_brackets:
                if not unmatched_brackets:
                    return False

                opening = unmatched_brackets.pop()
                if opening != bracket_pairs[char]:
                    return False

            else:
                return False

        return not unmatched_brackets
```

## Step3

```python
class Solution:
    def isValid(self, s: str) -> bool:
        unmatched_brackets = []
        bracket_pairs = {
                         '}': '{',
                         ')': '(',
                         ']': '[',
                       }

        opening_brackets = bracket_pairs.values()
        closing_brackets = bracket_pairs.keys()

        for charactor in s:
            if charactor in opening_brackets:
                unmatched_brackets.append(charactor)

            elif charactor in closing_brackets:
                if not unmatched_brackets:
                    return False

                opening = unmatched_brackets.pop()
                if opening != bracket_pairs[charactor]:
                    return False

            else:
                return False

        return not unmatched_brackets
```
