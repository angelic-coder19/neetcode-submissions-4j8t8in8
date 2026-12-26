class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        n = len(nums)
        l, r = 0, n - 1
        res = [None]  * n
        write = n - 1
        while l <= r:
            if abs(nums[l]) > abs(nums[r]):
                res[write] = nums[l] ** 2
                l += 1
            else:
                res[write] = nums[r] ** 2
                r -= 1
            
            write -= 1
        
        return res


