class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        s1_map = {}
        for c in s1:
            s1_map[c] = s1_map.get(c, 0) + 1

        curr = {}
        l = 0
        r = 0
        while r < len(s1)-1:
            c = s2[r]
            curr[c] = curr.get(c, 0) + 1
            r += 1

        while r < len(s2):
            curr[s2[r]] = curr.get(s2[r], 0) + 1
            found = True
            for c in s1_map:
                if c not in curr or s1_map[c] != curr[c]:
                    found = False
                    break
            
            if found:
                return True

            curr[s2[l]] -= 1
            l += 1
            r += 1

        return False 
