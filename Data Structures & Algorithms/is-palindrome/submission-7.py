class Solution:
    def isPalindrome(self, s: str) -> bool:
        n = len(s) 
        l, r = 0, n - 1
        while l < r:
            while not s[l].isalnum() and l + 1 < n:
                l += 1
            while not s[r].isalnum() and r >= 0:
                r -= 1 
            
            if s[l].lower() != s[r].lower():
                return False
            
            l += 1
            r -= 1
        
        return True