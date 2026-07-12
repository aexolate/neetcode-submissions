class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        letter_i = 0

        def dfs(r, c, letter_i):
            if letter_i >= len(word):
                return True

            if r < 0 or r >= len(board) or c < 0 or c >= len(board[0]):
                return False

            if board[r][c] == word[letter_i]:
                board[r][c] = '#'
                res = dfs(r + 1, c, letter_i + 1) or \
                    dfs(r - 1, c, letter_i + 1) or \
                    dfs(r, c + 1, letter_i + 1) or \
                    dfs(r, c - 1, letter_i + 1)
                board[r][c] = word[letter_i]
                return res
            else:
                return False


        for r in range(len(board)):
            for c in range(len(board[0])):
                if dfs(r,c,0):
                    return True

        return False
