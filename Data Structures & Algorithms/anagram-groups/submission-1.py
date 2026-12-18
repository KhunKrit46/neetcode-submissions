class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list) # character count : list of anagrams
        for s in strs:
            counts = [0] * 26 # a ... z
            for c in s:
                char = ord(c) - ord('a')
                counts[char] += 1
            res[tuple(counts)].append(s)
        return list(res.values())
        


            
                
        