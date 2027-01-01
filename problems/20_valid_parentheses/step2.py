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

