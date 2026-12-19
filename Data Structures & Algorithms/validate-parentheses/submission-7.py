class Solution:
    def isValid(self, s: str) -> bool:
        # [(])
        brackets = {'(': ')', '{': '}', '[': ']'}
        stack = []
        for c in s:
            if c in brackets:
                stack.append(c)
            else:
                if not stack:
                    return False
                open_bracket = stack.pop()
                if c != brackets[open_bracket]:
                    return False
        return len(stack) == 0

