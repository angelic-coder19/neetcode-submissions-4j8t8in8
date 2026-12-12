"""
input: array of strings
output: string representing the longest commong prefix for all strs

if we have empty string? -> return 

- Trie data structure 

Plan: 
implement a trie node:
    each level represents possible letters
    a char is mapped to a list of other chars 
    (root)
        |
    {d: Node}
         \
         {a: Node}  <- stop when we have more than 1 children
              \ 
              {n: Node, g: Node, m: Node}
                   \          \
                   {c: Node}  {}
start an empty string
start at the root of the node down 
    If there is more than 1 child char at this level 
        Exit and return the string

    add the char at this point to res string


"""
class Trie:
    def __init__(self, end=False):
        self.children={}
        self.end=end


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        root = Trie()
        for s in strs:
            curr = root
            for i in range(len(s)):
                if s[i] not in curr.children:
                    curr.children[s[i]] = Trie(i == len(s) - 1)
                
                curr = curr.children[s[i]] 
            curr.end = True
        
        res = ""
        if len(strs) == 0:
            return res

        curr = root
        for c in strs[0]:
            if len(curr.children) > 1 or curr.end:
                return res
            
            res += c
            curr = curr.children[c]


        return res







        