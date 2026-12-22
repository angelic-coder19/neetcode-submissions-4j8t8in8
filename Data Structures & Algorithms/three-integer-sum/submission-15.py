"""
Input: Integer array 
Output: list of lists of triplets that add up 0

- The least number of elements in the array is 3
 [-1,0,1,2,-1,-4] >> [-4,-1,-1,0,1,2].  needed=0, 3
                                 ^ l r
[-1,-1,2][-1,0,1]
- Sort the input array first
- declear a list of seen numbers (the result)
- iterate over each number
    set a left pointer to point to the immdieate next pointer
    set right pointer to point to the end of the array
    find the difference needed to reach zero (-curr_number)
    while the left is less than right pointer
        calculate what we have now sum of number at left and number at right
        - if the sum is equal to the needed number, 
            append the three numbers in a list to the restult array
        - If the sum is greater than the needed:   
            lower the right pointer
        - If the sum is less than the needed:
            increment the left pointer

- Return the list of results 
"""
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = list()
        nums.sort()
        n = len(nums)
        for i in range(n - 2):
            if i != 0 and nums[i] == nums[i - 1]:
                continue

            l, r = i + 1, n - 1
            while l < r:
                needed = 0 - nums[i]
                have = nums[l] + nums[r]
                if needed == have:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1

                    while nums[l - 1] == nums[l] and l < r:
                        l += 1
                
                elif needed > have:
                    l += 1
                else: 
                    r -= 1
        
        return res

        