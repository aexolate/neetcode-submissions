class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        def dfs(left, right, s):
            if left + right > 2 * n:
                return

            if right > left:
                return

            if len(s) == 2 * n and left == right:
                res.append(s)
            
            dfs(left + 1, right, s + '(')
            dfs(left, right + 1, s + ')')
            
        res = []
        dfs(0, 0, '')
        return res


