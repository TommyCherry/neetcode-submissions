class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        opposites = {
        ')': '(', 
        '}': '{',
        ']': '['
        }
        
        for char in s:
            if stack and char in opposites and stack[-1] == opposites[char]:
                stack.pop()
            else:
                stack.append(char)
        return not stack