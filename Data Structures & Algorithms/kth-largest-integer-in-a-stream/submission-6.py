import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = []
        for i in nums:
            if len(self.heap) < k:
                heapq.heappush(self.heap, i)
            else:
                if i > self.heap[0]:
                    heapq.heappop(self.heap)
                    heapq.heappush(self.heap, i)
        
    def add(self, val: int) -> int:
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, val)

        elif val < self.heap[0]:
            pass
        else:
            heapq.heapreplace(self.heap, val)   
        return self.heap[0]