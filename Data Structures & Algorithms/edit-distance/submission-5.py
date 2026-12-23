class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        if len(word2) > len(word1):
            word1, word2 = word2, word1

        m, n = len(word1), len(word2)
        dp = [n - j for j in range(n + 1)]

        for i in range(m - 1, -1, -1):
            nextDp = [0] * (n + 1)
            nextDp[n] = m - i
            for j in range(n - 1, -1, -1):
                if word1[i] == word2[j]:
                    nextDp[j] = dp[j + 1]
                else:
                    nextDp[j] = 1 + min(dp[j], nextDp[j + 1], dp[j + 1])
            dp = nextDp

        return dp[0]