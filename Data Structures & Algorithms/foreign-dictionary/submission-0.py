class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {}

        for word in words:
            for c in word:
                adj[c]= set()

        for i in range(len(words)-1):
            w1=words[i]
            w2=words[i+1]
            minlen= min(len(w1),len(w2))

            if len(w1)> len(w2) and w1[:minlen] == w2[:minlen]:
                return ""
            
            for i in range(minlen):
                if w1[i]!=w2[i]:
                    adj[w1[i]].add(w2[i])
                    break

        ######
        visit ={}
        res = []

        def dfs(char):
            if char in visit:
                return visit[char]

            visit[char] = True
            for neighb in adj[char]:
                if dfs(neighb):
                    return True
            res.append(char)
            visit[char]= False

        for c in adj:
            if dfs(c):
                return ""

        res.reverse()
        return "".join(res)
                
