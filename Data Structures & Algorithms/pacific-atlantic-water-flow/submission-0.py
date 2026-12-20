class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        pac, atl = set(), set()

        def dfs(r,c,vis,prevH):
            if(r==ROWS or c==COLS or r<0 or c<0 or (r,c) in vis or heights[r][c]<prevH):
                return

            vis.add((r,c))
            dfs(r+1,c,vis,heights[r][c])
            dfs(r-1,c,vis,heights[r][c])
            dfs(r,c+1,vis,heights[r][c])
            dfs(r,c-1,vis,heights[r][c])

        
        for c in range(COLS):
            dfs(0,c,pac,0)
            dfs(ROWS-1,c,atl,0)

        for R in range(ROWS):
            dfs(R,0,pac,0)
            dfs(R,COLS-1,atl,0)

        res=[]

        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in pac and (r,c) in atl:
                    res.append([r,c])

        return res