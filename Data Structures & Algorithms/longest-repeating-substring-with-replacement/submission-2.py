class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freqs = dict()
        end = max_len = 0
        for start in range(len(s)):
            freqs[s[start]] = 1 + freqs.get(s[start], 0)

            while (start - end + 1) - max(freqs.values()) > k:
                freqs[s[end]] -= 1 
                end += 1
            
            max_len = max(max_len, (start - end + 1))
        
        return max_len