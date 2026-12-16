"""
Input: a string with alphabetical chars a-z, numeric representing times, [,]
output: decoded strings of just aphabetical chars

- Always well formated num always comes before [
- input can be nested 

- stack to save work done so far
- so_far string to hold the string we've decoded so far
- num var to hold string the number part of string (number of repeats)

- Go throgh each character in the string once 
    - if the char is a number 
        add to num string
    - if char is letter:
        add to decoded string
    - if char  is opening brace
        - we need to save what we've seen so far
        - save the number part and string part to the stack 
        - reset string so far and num strings
    
    - if char is closing brace:
        remove the last saved string and the number of times by poping from stack
        - Add the current string repeated number times to previous string 
    
return string so far

"""

class Solution:
    def decodeString(self, s: str) -> str:
        stack = list()
        so_far = num = ""
        for c in s:
            if c.isnumeric():
                num += c

            elif c.isalpha():
                so_far += c

            elif c == "[":
                stack.append((so_far, num))
                num = ""
                so_far = "" 
            
            elif c == "]":
                saved_str, times = stack.pop()
                so_far = saved_str + so_far * int(times)
        
        return so_far



        