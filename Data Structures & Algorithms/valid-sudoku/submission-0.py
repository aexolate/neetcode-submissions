class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        DOT = "."

        # check row-wise
        for i in range(9):
            hashset = set()

            for j in range(9):
                if board[i][j] != DOT:
                    if board[i][j] in hashset:
                        return False
                    hashset.add(board[i][j])

        # check column-wise
        for j in range(9):
            hashset = set()

            for i in range(9):
                if board[i][j] != DOT:
                    if board[i][j] in hashset:
                        return False
                    hashset.add(board[i][j])

        squares = defaultdict(set)

        for i in range(9):
            for j in range(9):
                if board[i][j] != DOT:
                    if board[i][j] in squares[i // 3, j // 3]:
                        return False

                    squares[i // 3, j // 3].add(board[i][j])


        return True