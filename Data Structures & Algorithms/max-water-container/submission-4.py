"""
input: int array heights of bars
output: integer maximum amout of water a container formed by two bars can store

- amount of water is the product of dist between two bars and the min height the two bars
    water = (r - l) * min(heighs[l], heights[r])
- Start by maximizing distance between any two bars
    - Set left pointer to beginning and right pointer at opposite end
- Record max_water var to keep track of max volume, starts at 0
- We cant have one bar hold water, so we stop when two pointers are equal
    - calculate water using water formula
    - update the max_water var if neccessary
    - Update the pointer at the lower height

- Return max_water var
           0 1 2 3 4 5 6 7
heights = [1,7,2,5,4,7,3,6] max_water = 36
             l             
             r
        water = 2

"""
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water = 0
        l, r = 0, len(heights) - 1
        while l < r:
            water = (r - l) * min(heights[l], heights[r])
            max_water = max(water, max_water)

            if heights[l] < heights[r]:
                l += 1
            else: 
                r -= 1
        return max_water

        