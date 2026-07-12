class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []
        START = 0
        END = 1

        prev_end = -1

        intervals.sort()
        print(intervals)

        for interval in intervals:
            if interval[START] <= prev_end:
                prev = res.pop()
                res.append([prev[START], max(interval[END], prev[END])])
                prev_end = max(interval[END], prev[END])
            else:
                res.append(interval)
                prev_end = interval[END]

        return res