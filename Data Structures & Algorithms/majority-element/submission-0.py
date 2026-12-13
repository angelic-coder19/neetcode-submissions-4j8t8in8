"""
Input: array of ints
output: the integer that appears more than n/2 times in the array

- Sort the array, 
- return the number at the middle of the array
   [5,5,1,1,1,5,5] > [1,1,1,5,5,5,5] 
    ^                          ^
O(nlogn) 



"""
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        nums.sort()
        return nums[len(nums)//2]