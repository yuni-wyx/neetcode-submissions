class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        dic = {
            ')': '(',
            ']': '[',
            '}': '{'
        }

        for i in s:
            if i in dic:
                expected = dic[i]
            
                if not stack or stack[-1] != expected:
                    return False
                stack.pop()
            
            else:
                stack.append(i)
        
        return len(stack) == 0