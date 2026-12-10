"""
input: list of strings. lowercase. 
output: list of lists of strings that are anagrams

["act","pots","tops","cat","stop","hat"]
                                   ^
{act: [act, cat], opst: [pots, tops, stop], aht: [hat]}
[[act, cat], [pots, tops, stop], [hat]]

create a hashmap mapping each sorted word to a list of strings
iterate over each word
    sort the string 
    if it exists in the dict, add to dict or create the hash

return the values in a list

"""

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        unique = dict()
        for s in strs: 
            sorted_s = "".join(sorted(s))
            if sorted_s in unique:
                unique[sorted_s].append(s)
            else: 
                unique[sorted_s] = [s] 
        
        return [anagram for anagram in unique.values()]