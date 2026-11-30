from collections import defaultdict
from bisect import bisect_right

class SnapshotArray:

    def __init__(self, length: int):
        self.history = defaultdict(list)
        self.snap_id = 0

    def set(self, index: int, val: int) -> None:
        h = self.history[index]

        if h and h[-1][0] == self.snap_id:
            h[-1] = (self.snap_id, val)
        else:
            h.append((self.snap_id, val))

    def snap(self) -> int:
        self.snap_id += 1
        return self.snap_id - 1

    def get(self, index: int, snap_id: int) -> int:
        h = self.history.get(index, [])

        i = bisect_right(h, (snap_id, float('inf'))) - 1

        return h[i][1] if i >= 0 else 0