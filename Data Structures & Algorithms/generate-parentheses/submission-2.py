class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        stack = []

        def dfs(open_count, close_count):
            if open_count == close_count == n:
                res.append("".join(stack))
                return

            # Choice 1: 加入左括號
            if open_count < n:
                stack.append("(")
                dfs(open_count+1, close_count)
                stack.pop()
            
            # Choice 2: 加入右括號
            if close_count < open_count:
                stack.append(")")
                dfs(open_count, close_count+1)
                stack.pop()

        dfs(0, 0)
        return res

