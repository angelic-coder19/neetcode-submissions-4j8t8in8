"""
Input: array of ints
output: the integer that appears more than n/2 times in the array

- Sort the array, 
- return the number at the middle of the array
   [1,1,1,5,5,5,5] > [1,1,1,5,5,5,5] 
        lr                          ^
O(nlogn) 

Booyer Moore's Algorithm:
- Set a candidate and a count to zero 
- Go through each number in the array
    If the candidate is equal to the number:
        increment the counter by 1 
    if the candidate is not equal to the number:
        decrement the counter by 1

    if the counter is at 0:
        replace the candiate with this new number

- Guaranteed to remain with the majority element at the end
"""
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candidate = counter = 0
        for n in nums:
            if counter == 0:
                candidate = n

            if candidate == n:
                counter += 1 
            else: 
                counter -= 1
        
        return candidate