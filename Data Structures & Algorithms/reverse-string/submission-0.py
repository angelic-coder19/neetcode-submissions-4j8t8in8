"""
Input: array of chars
Output: reversed array of strings

- Input is list
- Set two pointers at opposite ends of array
- While the arrays are not equal
    - Swap item at left pointer and with item at left pointer
    - increment left pointer, 
    - Decrement right pointer,


"""

class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        l, r = 0, len(s) - 1
        while l < r:
            s[l], s[r] = s[r], s[l]
            l += 1
            r -= 1
        
        