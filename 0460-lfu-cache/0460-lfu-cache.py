from collections import OrderedDict,defaultdict

class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.freq = defaultdict(OrderedDict)
        self.min_f = 1
        self.cache = {}

    def get(self, key: int) -> int:
        if key in self.cache:
            v,f = self.cache[key]
            self.cache[key] =(v,f+1)
            self.freq[f+1][key] = None
            del self.freq[f][key]
            if len(self.freq[f]) == 0:
                if f == self.min_f:
                    self.min_f += 1
                del self.freq[f]
            return v
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            _,f = self.cache[key]
            self.cache[key] = (value,f)
            self.get(key)
        else:
            if len(self.cache) == self.capacity:
                del self.cache[((self.freq[self.min_f]).popitem(last=False))[0]]
                if len(self.freq[self.min_f]) == 0:
                    del self.freq[self.min_f]
            self.cache[key] = (value,1)
            self.freq[1][key] = None
            self.min_f = 1



# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)