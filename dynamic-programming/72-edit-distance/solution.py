class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        # base cases
        for i in range(m + 1):
            dp[i][0] = i          # delete all of word1[:i]
        for j in range(n + 1):
            dp[0][j] = j          # insert all of word2[:j]
        
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    # match, free op. take diagonal left
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    replace = dp[i - 1][j - 1]  # replace, take diagonal
                    delete = dp[i - 1][j] # delete, take up
                    insert = dp[i][j - 1] # insert, take left

                    # dp[i][j] = minimum operations to turn word1[0..i) into word2[0..j)
                    dp[i][j] = 1 + min(replace, delete, insert)
        
        # for p in dp:
        #     print(p)

        return dp[m][n]   
