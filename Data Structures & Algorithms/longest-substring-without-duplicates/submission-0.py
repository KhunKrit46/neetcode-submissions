class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # zxyzxyz xyzzzy xxypyzy
        # if s[r] in seen:
        # if s[l] == s[r] do l += 1
        # else reset l to r 
        # 
        n = len(s)
        l, r = 0, 0
        charSet = set()
        res = 0
        while r < len(s):
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1
            charSet.add(s[r])
            res = max(res, r - l + 1)
            r += 1
        return res
