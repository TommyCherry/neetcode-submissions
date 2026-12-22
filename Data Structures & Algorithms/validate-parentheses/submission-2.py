class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        opposites = {
        ')': '(', 
        '}': '{',
        ']': '['
        }
        
        for char in s:
            if char in opposites:
                if not stack or stack[-1] != opposites[char]:
                    return False
                stack.pop()
            else:
                stack.append(char)
        return not stack