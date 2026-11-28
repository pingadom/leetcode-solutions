import random

class RandomizedSet:

    def __init__(self):
        self.seen = {}
        self.nums = []

    def insert(self, val: int) -> bool:
        if val in self.seen:
            return False

        self.seen[val] = len(self.nums)
        self.nums.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.seen:
            return False

        index = self.seen[val]
        last = self.nums[-1]

        self.nums[index] = last
        self.nums.pop()
        self.seen[last] = index
        del self.seen[val]

        return True

    def getRandom(self) -> int:
        return random.choice(self.nums)