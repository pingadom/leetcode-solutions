import heapq

class SeatManager:

    def __init__(self, n: int):
        self.unreserved = list(range(1, n + 1))
        heapq.heapify(self.unreserved)
        self.reserved = set()
        print(self.unreserved)

    def reserve(self) -> int:
        while self.unreserved:
            if self.unreserved[0] in self.reserved:
                heapq.heappop(self.unreserved)
            else:
                break
        if self.unreserved:
            t = heapq.heappop(self.unreserved)
            while self.unreserved and self.unreserved[0] == t:
                heapq.heappop(self.unreserved)
            self.reserved.add(t)
            return t

    def unreserve(self, seatNumber: int) -> None:
        heapq.heappush(self.unreserved,seatNumber)
        self.reserved.remove(seatNumber)
        


# Your SeatManager object will be instantiated and called as such:
# obj = SeatManager(n)
# param_1 = obj.reserve()
# obj.unreserve(seatNumber)