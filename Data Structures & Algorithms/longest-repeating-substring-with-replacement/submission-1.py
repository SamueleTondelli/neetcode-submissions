class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        r = 0
        curr = {}
        max_len = 0
        while r < len(s):
            nc = s[r]
            if nc in curr:
                curr[nc] += 1
            else:
                curr[nc] = 1
            
            max_chars = 0
            for c in curr:
                if curr[c] > max_chars:
                    max_chars = curr[c]
            n_repl = (r + 1 - l) - max_chars

            while n_repl > k:
                curr[s[l]] -= 1
                l += 1
                max_chars = 0
                for c in curr:
                    if curr[c] > max_chars:
                        max_chars = curr[c]
                n_repl = (r + 1 - l) - max_chars
            
            if l <= r and (r + 1 - l) > max_len:
                max_len = r + 1 - l
            
            r += 1
        return max_len
        
                