class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            "(":")",
            "[":"]",
            "{":"}"
        }
        stack = []

        for i in s:
            if i in pairs:
                stack.append(i)
            elif not stack or i != pairs[stack.pop()]:
                return False
        return not stack