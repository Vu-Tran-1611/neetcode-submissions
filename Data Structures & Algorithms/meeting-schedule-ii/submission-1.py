"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int: 
        if not intervals: return 0 
        intervals.sort(key = lambda x:x.start)
        res = 1  
        prevEnd = intervals[0].end
        for interval in intervals[1:]: 
            if interval.start < prevEnd: 
                res += 1 
                prevEnd = interval.end 
        
        return res 
