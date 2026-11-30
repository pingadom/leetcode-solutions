from collections import deque, defaultdict
from sortedcontainers import SortedList

class Router:

    def __init__(self, memoryLimit: int):
        self.limit = memoryLimit
        self.q = deque()
        self.t = defaultdict(SortedList)
        self.exist = set()

    def addPacket(self, source: int, destination: int, timestamp: int) -> bool:
        packet = (source, destination, timestamp)

        if packet in self.exist:
            return False

        if len(self.q) == self.limit:
            self.forwardPacket()

        self.q.append(packet)
        self.t[destination].add(timestamp)
        self.exist.add(packet)

        return True

    def forwardPacket(self) -> list[int]:
        if not self.q:
            return []

        a, b, c = self.q.popleft()
        self.exist.remove((a, b, c))
        self.t[b].pop(0)

        return [a, b, c]

    def getCount(self, destination: int, startTime: int, endTime: int) -> int:
        timestamps = self.t[destination]

        return (
            timestamps.bisect_right(endTime)
            - timestamps.bisect_left(startTime)
        )