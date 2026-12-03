class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix[0])
        n = len(matrix)
        b, e = 0, (m * n - 1)
        while b <= e:
            mid = (b + (e - b) // 2)
            midx = mid // m
            midy = mid % m
            if matrix[midx][midy] < target:
                b = mid + 1
            elif matrix[midx][midy] > target:
                e = mid - 1
            else:
                return True
        return False
        
        