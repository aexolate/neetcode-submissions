class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ROWS = 9
        COLS = 9

        boxes = [[set() for _ in range(3)] for _ in range(3)]

        for i in range(ROWS):
            row_check = set()
            for j in range(COLS):
                if board[i][j] in row_check and board[i][j] != '.':
                    return False
                row_check.add(board[i][j])

        for j in range(COLS):
            col_check = set()
            for i in range(ROWS):
                if board[i][j] in col_check and board[i][j] != '.':
                    return False
                col_check.add(board[i][j])

        for i in range(ROWS):
            for j in range(COLS):
                si = i//3
                sj = j//3
                if board[i][j] in boxes[si][sj] and board[i][j] != '.':
                    return False
                boxes[si][sj].add(board[i][j])

        return True
