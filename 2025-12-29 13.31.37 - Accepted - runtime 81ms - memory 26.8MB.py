class Solution:
    def maxMatrixSum(self, matrix: List[List[int]]) -> int:
        # Key insight: We can always make all values positive except possibly one
        # If odd number of negatives, we keep the smallest absolute value negative
        # Time: O(n^2), Space: O(1)
        
        total = 0
        min_abs = float('inf')
        neg_count = 0
        
        for row in matrix:
            for val in row:
                total += abs(val)
                min_abs = min(min_abs, abs(val))
                if val < 0:
                    neg_count += 1
        
        # If odd number of negatives, we must keep one value negative
        if neg_count % 2 == 1:
            total -= 2 * min_abs
        
        return total