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

