"""
input: two strings s, t
output: True -> all chars in s occur in t same number of times
        Fasle -> otherwise

- Dictionary: maps each char to num of occuraces
    - characters of s 

loop over each char in t
    check if char is not in dictionary
        - Return False
    
    reduce letter's count in dict
    if letter's count is 0:
        delete this letter from dict

return True if dictionary is empty Else false
{}.  {carrace}
                ^    
        

"""
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts = {}
        for c in s:
            if c in counts: 
                counts[c] += 1
            else:
                 counts[c] = 1
        
        for c in t: 
            if c not in counts:
                return False
            
            counts[c] -= 1
            if counts[c] == 0:
                del counts[c]
        
        return True if not counts else False

                
        