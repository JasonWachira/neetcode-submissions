class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix) - 1
        n = len(matrix[0]) - 1
        row_l, row_r = 0, m
        row = 0
        while row_l <= row_r:
            mid = row_l + ((row_r - row_l) // 2)
            if mid == m:
                row = mid
                break
            if matrix[mid][0] <= target and matrix[mid+1][0] > target:
                row = mid
                break
            elif matrix[mid][0] < target:
                row_l = mid+1
            else:
                row_r = mid-1
        col_l, col_r = 0, n
        while col_l <= col_r:
            mid = col_l + ((col_r-col_l)//2)
            if matrix[row][mid] < target:
                col_l = mid+1
            elif matrix[row][mid] > target:
                col_r = mid-1
            else:
                return True
        return False