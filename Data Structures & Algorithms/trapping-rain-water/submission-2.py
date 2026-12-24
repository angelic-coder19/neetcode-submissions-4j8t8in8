class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        before = [0] * n
        after = [0] * n

        for i in range(1, n):
            j = n - i - 1
            before[i] = max(before[i - 1], height[i - 1])
            after[j] = max(after[j + 1], height[j + 1])
        
        total_water = 0
        for i in range(n):
            water = min(before[i], after[i]) - height[i]

            if water > 0:
                total_water += water
        
        return total_water