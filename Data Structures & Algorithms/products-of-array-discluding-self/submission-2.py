"""
input: array of ints
output: array with the product of all other elements except itself
[1,-1,0,0,0]
[-1,0,1,2,3]
[ 0,6,6,3,1]
[0,-6,0,0,0] = res

[1,1,2,8]
[1,2,4,6] > [48, 24, 12, 8]
[48,24,6,1]
Time: O(n), space: O(n)
[48, 24,12, 8]
- Create two dicts, prefix product, postfix
- go through each number in array
    before (1 or prefix[num_idx - 1]) 
    prefix[idx] = before * num
- go through each number in reversed array
    after (1 or postfix[num_idx + 1]) 
    prefix[idx] = after * num

- create res array
- for index
    add (prefix * postfix)
"""
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = dict()
        for i in range(n):
            before = nums[i - 1] if i - 1 >= 0 else 1
            prefix[i] = prefix.get(i - 1, 1) * before
        
        postfix = dict()
        for i in range(n-1, -1, -1):
            after = nums[i + 1] if i + 1 < n else 1 
            postfix[i] = postfix.get(i + 1, 1) * after
        
        #print(prefix, "\n", postfix)
        res = list()
        for i in range(n):
            res.append(prefix[i] * postfix[i])
        
        return res






