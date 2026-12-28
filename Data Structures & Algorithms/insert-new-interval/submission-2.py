class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        inserted = False
        for i in range(len(intervals)):
            if intervals[i][0] < newInterval[0]:
                res.append(intervals[i])
            else:
                if not inserted:
                    res.append(newInterval)
                    inserted = True
                res.append(intervals[i])
        if not inserted:
            res.append(newInterval)
        
        output = [res[0]]
        for start, end in res[1:]:
            cur_end = output[-1][1]
            if start <= cur_end:
                output[-1][1] = max(cur_end, end)
            else:
                output.append([start, end])

        return output