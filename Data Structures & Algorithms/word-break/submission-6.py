class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        wset = set(wordDict )
        memo = [None] * len(s)
       
        def dfs(i):
            
            
            if i == len(s) :
                return True

            if memo[i] is not None:
                return memo[i]

            for j in range(i,len(s)):

                if (s[i:j+1] in wset):
                    if dfs(j+1):
                        memo[i] = True
                        return True
                
            memo[i] = False
            return False

        return dfs(0)
                    