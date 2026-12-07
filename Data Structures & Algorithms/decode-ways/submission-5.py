class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == "0":
            return 0
        n = len(s)
        if n == 1:
            return 1
        dp = [0 for _ in range(n)]
        dp[0] = 1
        if s[1] != "0":
            dp[1] = 1
        
        if int(s[:2]) <= 26:
            dp[1] += 1

        for i in range(2, n):
            curr = int(s[i])
            prev = int(s[i-1])
            if curr > 0:
                dp[i] = dp[i-1]
            if curr + prev*10 <= 26 and prev > 0:
                dp[i] += dp[i-2]

        return dp[-1]
        