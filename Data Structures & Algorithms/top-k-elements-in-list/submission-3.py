"""
Input: list of integers, integer k
Output: list of k integers

- return the top k integers in a list

Q: is the input array sorted? > 
Q: minimum number of integers in the array? > 1 

Approach: bucket sort
- create a dictionary to count each element in the array
- create an array of arrays mapping each count, to the numbers that occur that many times
- declare a results array
- iterate from the end of the array k times
    - if the list is not empty go throur each number and k is greater than 0
        - add element to result
        - decrement k
- 
"""
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for n in nums:
            if n in counts:
                counts[n] += 1
            else:
                counts[n] = 1
        
        groups = [None] * len(nums)
        #print(groups)
        for num in counts:
            if groups[counts[num] - 1]:
                #print(groups[counts[num] - 1])
                groups[counts[num] - 1].append(num)
            else:
                groups[counts[num] - 1] = [num]
        
        #print(groups)
        
        res = []
        while len(groups) > 0:
            if groups[-1] and k > 0:
                for n in groups[-1]:
                    res.append(n)
                    k -= 1
            groups.pop()
        
        return res
        