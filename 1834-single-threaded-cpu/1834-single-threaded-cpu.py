import heapq

class Solution:
    def getOrder(self, tasks: list[list[int]]) -> list[int]:
        tasks = sorted((e, p, i) for i, (e, p) in enumerate(tasks))
        ptr = 0
        heap = []
        res = []
        t = 0

        while ptr < len(tasks) or heap:

            if not heap:
                t = max(t, tasks[ptr][0])

            while ptr < len(tasks) and tasks[ptr][0] <= t:
                e, p, i = tasks[ptr]
                heapq.heappush(heap, (p, i))
                ptr += 1

            p, i = heapq.heappop(heap)
            res.append(i)
            t += p

        return res