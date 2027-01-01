class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        index = 0
        l, r = 0, len(matrix[0]) - 1
    
        for row in range(len(matrix)):
            if matrix[row][0] <= target and matrix[row][len(matrix[0]) - 1] >= target:
                index = row

        while l <= r:
            m = (l + r) // 2
            if  target > matrix[index][m]:
                l = m + 1
            elif target < matrix[index][m]:
                r = m - 1
            else:
                return True

        return False