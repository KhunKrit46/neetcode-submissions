class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)

        if n == 1:
            return 1

        # AAABABB replace B at index 3 with A, this gives us 5 length
        # winlen - most frequent letter <= k then its valid window
        result = 1
        dic = {} # char: count
        l, r = 0, 0
        while r < n:
            if s[r] in dic:
                dic[s[r]] += 1
            else:
                dic[s[r]] = 1
            
            maxf = max(dic.values())
            winlen = r - l + 1
            if winlen - maxf <= k:
                result = max(result, winlen)
                r += 1
            else:
                dic[s[l]] -= 1
                dic[s[r]] -= 1
                l += 1

        return result
                