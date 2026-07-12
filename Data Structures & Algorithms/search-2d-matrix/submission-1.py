class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])
        
        upper = 0
        lower = rows - 1

        while upper <= lower:
            mid = (upper + lower) // 2
            if target < matrix[mid][0]:
                lower = mid - 1
            elif target > matrix[mid][cols - 1]:
                upper = mid + 1
            else:
                l = 0
                r = cols - 1

                while l <= r:
                    c = (l + r) // 2
                    if target < matrix[mid][c]:
                        r = c - 1
                    elif target > matrix[mid][c]:
                        l = c + 1
                    else:
                        return True
                return False

        return False