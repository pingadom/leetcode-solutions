class StockSpanner:

    def __init__(self):
        self.nums = []
        self.maxn = 0
        self.extra = []
        self.spans = [0]
    def next(self, price: int) -> int:
        if price >= self.maxn:
            self.maxn = price
            self.nums.append(price)
            self.spans.append(len(self.nums))
            return len(self.nums)
        span = 1
        if len(self.nums) > 1 and price == self.nums[-1]:
            self.nums.append(price)
            self.spans.append(self.spans[-1]+1)
            return self.spans[-1]
        while self.nums and self.nums[-1] <= price:
            self.extra.append(self.nums.pop())
        span += len(self.extra)
        self.nums = self.nums + self.extra
        self.extra = []
        self.nums.append(price)
        self.spans.append(span)
        return span
            


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)