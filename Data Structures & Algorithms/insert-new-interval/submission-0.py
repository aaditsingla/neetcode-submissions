class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        res = [] 

        for i in range(0,len(intervals)):
            if newInterval[0]> intervals[i][1]:
                res.append(intervals[i])

            elif newInterval[1]< intervals[i][0]:
                res.append(newInterval)
                return res + intervals[i:]

            else:
                start = min(newInterval[0], intervals[i][0])
                end = max(newInterval[1], intervals[i][1])
                newInterval=[start,end]

        res.append(newInterval)
        return res
        