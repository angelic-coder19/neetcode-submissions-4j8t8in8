"""
input: list of ints
output: list of indices [smaller_idx, larget_idx]

- Are integers unique? -> Not unique numbers
- Indices are unique so differences are unique

Hashmap store differences as keys -> indices as values
iterate through over the list of ints
    calculate the difference 
    diff = target - int
    if the difference is in the dict:
        return [dict[index], current index]
    
    add the difference as a key and current index as value
[3, 4, 5, 6] t = 7 
    ^
 diffs = {3: 0}
"""
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diffs = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in diffs:
                return [diffs[diff], i]
            
            diffs[nums[i]] = i
        
