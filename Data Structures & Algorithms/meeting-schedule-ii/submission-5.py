"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key= lambda x:x.start)
        conflict = []
        for i in intervals:
            if conflict and conflict[0]<= i.start:
                heapq.heappop(conflict)
            
            heapq.heappush(conflict, i.end)
        return len(conflict)