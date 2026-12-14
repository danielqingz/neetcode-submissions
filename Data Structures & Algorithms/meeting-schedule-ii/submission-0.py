"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        heap = []
        intervals.sort(key=lambda x: x.start)
        count = 0

        for i in range(len(intervals)):
            if heap and intervals[i].start >= heap[0]:
                heapq.heappop(heap)
                count -= 1
            heapq.heappush(heap, intervals[i].end)
            count += 1
        return count