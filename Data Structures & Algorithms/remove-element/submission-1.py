"""
input: array if integers, integer val
output: the number of elements that are still in the array 

- removal must be inplace > no extra memory
- The first non val elements must be at the beginning of the array
- Can the values at be in any order? > arrangement doesn't matter - scorore sorts
- Size of array must be maintained
           !
[0,1,4,0,3,_,_,_], val = 2
               ^
set a pointer to beginning and end of array
counter for number of times we've seen val
increment left ptr until it is equal to length of array:
    if left pointer is val:
        set value at left ptr to _
        while value at right end is val or _:
            keep lowering it
        
        swap the values at left and right ptrs
        increment counter of times we've seen val
    increment l 
return length of nums - counter
       r      
[2, 2, _, _]
          l 

"""
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        n = len(nums) # [3, 2, 2, 3] n = 4, r = 3
        l, r = 0, len(nums) - 1
        seen = 0
        while l < n:
            if nums[l] == val:
                nums[l] = -1
                while nums[r] == val or nums[r] == -1 and r > l:
                    r -= 1
                
                nums[l], nums[r] = nums[r], nums[l]
                
                seen += 1
            l += 1
        
        return n - seen
        