class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        last_idx = 0
        for i in range(len(nums)):
            if nums[i] != nums[last_idx]:
                nums[last_idx + 1], nums[i] = nums[i], nums[last_idx + 1]
                last_idx += 1
        
        return last_idx + 1