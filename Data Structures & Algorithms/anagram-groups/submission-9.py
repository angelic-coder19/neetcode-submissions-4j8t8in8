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
        # create hash map; keys are tuples; values are arrays of strings
        unique = defaultdict(list)

        # iterate over each string
        for s in strs:

            # create an array with counts each letter
            key = [0] * 26

            # loop over each chacter in the string
            for c in s: 
                # find its position in array and increment its counter
                key[ord(c) - ord('a')] += 1 

            # use this array as a tuple key for dictionary and add this string
            unique[tuple(key)].append(s)

        # return the list of lists
        return list(unique.values())