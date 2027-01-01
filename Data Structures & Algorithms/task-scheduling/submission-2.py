from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = {}
        for i in tasks:
            counts[i] = counts.get(i, 0) + 1

        heap = [-count for count in counts.values()]
        heapq.heapify(heap)

        cooldown = deque()
        time = 0

        while heap or cooldown:
            time += 1

            if cooldown and cooldown[0][1] == time:
                count, available_time = cooldown.popleft()
                heapq.heappush(heap, count)

            if heap:
                count = heapq.heappop(heap)
                count += 1

                if count < 0:
                    cooldown.append((count, time + n + 1))

        return time