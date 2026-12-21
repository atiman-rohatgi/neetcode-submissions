class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        """
        - each row is sorted
        - we run two BS
            - one to get the row, start in the mid row, check both ends of each row
            - second BS inside the row to get the element
        - if found return True else False
        - complexity
            - time = O(logm + logn)
            - space = O(1)
        """

        #first BS
        row = -1
        top = 0
        bottom = len(matrix)-1
        while top <= bottom:
            mid = (top+bottom) // 2
            if target < matrix[mid][0]:
                bottom = mid-1
            elif target > matrix[mid][-1]:
                top = mid+1
            elif matrix[mid][0] <= target <= matrix[mid][-1]:
                row = mid
                break
        
        #early check
        if row == -1:
            return False

        #second BS
        l = 0
        r = len(matrix[row])-1
        while l <= r:
            mid = (l+r) // 2
            if matrix[row][mid] == target:
                return True
            elif target < matrix[row][mid]:
                r = mid - 1
            else:
                l = mid + 1

        return False 
