"""
Input: a list of chars (numeric, "+" or "C" or "D")
Output: integer for the resulting score after all operations

- Stack of results of each operation (only integers)
- Go through each operation on list
    - Intergers:
        push them to result to result stack
    - "+":
        push the sum of stack[-1] and stack[-2] to the stack
    - "C"
        pop from the stack
    - "D"
        push double the element on top of the stack to the stack

- return sum of stack # O(n)

Time complexity: O(2n) > O(n)
Space complexity: O(n)
[5,-2,-4,9,5,14]
"""
class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = list()
        for op in operations:
            if op == "+":
                stack.append(stack[-1] + stack[-2])
            elif op == "C":
                stack.pop()
            elif op == "D":
                stack.append(stack[-1] * 2)
            else:
                stack.append(int(op))
        
        return sum(stack)