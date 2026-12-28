class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            "(":")",
            "[":"]",
            "{":"}"
        }
        stack = []

        for i in s:
            if i in pairs.keys():
                stack.append(i)

            if i in pairs.values():
                if not stack:
                    return False

                if i != pairs[stack[-1]]:
                    return False
                stack.pop()
        return not stack