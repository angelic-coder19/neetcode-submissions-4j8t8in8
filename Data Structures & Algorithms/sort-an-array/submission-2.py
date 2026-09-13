"""
Understanding: 
    Input: array of integers 
    Ouput: array of integers sorted in ascending order

    Constraints/Edgecases: 
    - There is at least one element in the array
    - Time complexity must be in O(nlog(n)) 
    - The list can already be sorted
    - No inbuilt funtions can be used

Match:
    - Recursion
    - Merge sort

Planning:
    [10,9,1,1,1,2,3,1] n=8
    [10,9,1,1] [1,2,3,1] 
    [10,9] [1,1]    [1,2] [3,1]
    [1,1,1,2,]
    [9, 10]   [1,3]
    - Declare two pionters for the ranges of values l and r
    - Declare temporary array to store values
    - Declare helper function that performs binary search 

"""
from collections import deque
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge(left, right):
            left, right = deque(left), deque(right)
            merged = []
            
            while left and right: 
                if left[0] > right[0]: 
                    merged.append(right[0])
                    right.popleft()
                else:
                    merged.append(left[0])
                    left.popleft()
                
            # One of the arrays still has values
            while left:
                merged.append(left[0])
                left.popleft()
            
            while right: 
                merged.append(right[0])
                right.popleft()
            
            return merged

        n = len(nums)
        if n == 1:
            return nums
        
        left = nums[0:n//2]
        right = nums[(n//2):]

        left = self.sortArray(left)
        right = self.sortArray(right)

        return merge(left, right)
        