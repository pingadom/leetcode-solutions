from collections import deque
from sortedcontainers import SortedList

class MKAverage:

    def __init__(self, m: int, k: int):
        self.m = m
        self.k = k

        self.q = deque()
        self.small = SortedList()
        self.middle = SortedList()
        self.large = SortedList()

        self.middle_sum = 0

    def addElement(self, num: int) -> None:
        self.q.append(num)

        if self.small and num <= self.small[-1]:
            self.small.add(num)

        elif self.large and num >= self.large[0]:
            self.large.add(num)

        else:
            self.middle.add(num)
            self.middle_sum += num

        if len(self.q) > self.m:
            old = self.q.popleft()

            if old in self.small:
                self.small.remove(old)

            elif old in self.large:
                self.large.remove(old)

            else:
                self.middle.remove(old)
                self.middle_sum -= old

        while len(self.small) > self.k:
            x = self.small.pop()
            self.middle.add(x)
            self.middle_sum += x

        while len(self.large) > self.k:
            x = self.large.pop(0)
            self.middle.add(x)
            self.middle_sum += x

        while len(self.small) < self.k and self.middle:
            x = self.middle.pop(0)
            self.small.add(x)
            self.middle_sum -= x

        while len(self.large) < self.k and self.middle:
            x = self.middle.pop()
            self.large.add(x)
            self.middle_sum -= x

    def calculateMKAverage(self) -> int:
        if len(self.q) < self.m:
            return -1

        return self.middle_sum // (self.m - 2 * self.k)