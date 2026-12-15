"""
Input: string of parenthesis 3 types only
Output: True if every opening parenthesis has corresponding closing 
        False otherwise

- There only three types of parenthesis
- There will be at least one char in string


- Stacks, dictionary

define all possible closing chars with corresponding opening chars
Iterate over each char
    if char is opening: 
        push it on the stack
    
    else:
        Check if the stack has items
            pop the stack to get last open paren
            # If the item on top of the stack is valid closing:
                continue
            # if the item on top of the stack is invalid:
                return False
        
        # There are no items on the stack: return False

return true if there are no more items on the stack else false

stack = []
"([{}])"
      ^
"""
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closing_par = {")": "(", "}": "{", "]": "["}
        for c in s:
            if c not in closing_par:
                stack.append(c)
                continue 
            
            if stack and stack.pop() == closing_par[c]:
                continue 
            
            return False
        
        return not stack



        