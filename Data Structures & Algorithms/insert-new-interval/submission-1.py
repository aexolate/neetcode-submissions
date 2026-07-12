class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        n = len(intervals)
        i = 0
        START = 0
        END = 1

        res = []

        # Add intervals before newInterval
        while i < n and intervals[i][END] < newInterval[START]:
            res.append(intervals[i])
            i += 1

        # Need to merge
        while i < n and newInterval[END] >= intervals[i][START]:
            newInterval[START] = min(newInterval[START], intervals[i][START])
            newInterval[END] = max(newInterval[END], intervals[i][END])
            i += 1
        
        res.append(newInterval)

        while i < n:
            res.append(intervals[i])
            i += 1

        return res

        