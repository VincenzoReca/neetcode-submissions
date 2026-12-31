import math
import heapq

class Solution:

    def distance(self, x1:int, x2:int, y1:int, y2:int):
        return (x1 - x2)**2 + (y1 - y2)**2

    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []

        for p in points:
            dist = self.distance(p[0], 0, p[1], 0)
            if len(heap) < k:
                heapq.heappush(heap, (-dist, p[0], p[1]))
            elif dist < -heap[0][0]:
                heapq.heapreplace(heap, (-dist, p[0], p[1]))
        return [[i[1], i[2]] for i in heap]