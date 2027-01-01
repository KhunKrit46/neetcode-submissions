class Solution:
    def minWindow(self, s: str, t: str) -> str:
        win, target = {}, {}
        for c in t:
            target[c] = target.get(c, 0) + 1
            win[c] = 0

        l, r = 0, 0
        have, need = 0, len(target)
        min_len, res = float("inf"), None
        while r < len(s):
            c = s[r]
            if c in target:
                win[c] += 1
                if win[c] == target[c]:
                    have += 1

            while have == need and l <= r:
                curr_len = r - l + 1
                if curr_len < min_len:
                    min_len = curr_len
                    res = (l, r)

                left_char = s[l]
                if left_char in target:
                    win[left_char] -= 1
                    if win[left_char] < target[left_char]:
                        have -= 1
                l += 1

            r += 1
        
        if res: 
            return s[res[0]: res[1] + 1]
        return ""
            
            
                

            
