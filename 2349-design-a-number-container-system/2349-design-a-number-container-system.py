from collections import defaultdict
import heapq

class NumberContainers:

    def __init__(self):
        self.container = defaultdict(list)
        self.index = {}
    
    def change(self, index: int, number: int) -> None:
        self.index[index] = number
        heapq.heappush(self.container[number],(index,number))

    def find(self, number: int) -> int:
        heap = self.container[number]

        while heap:
            i,n = heap[0]
            if self.index[i] == n:
                return i
            heapq.heappop(heap)
        
        return -1


# Your NumberContainers object will be instantiated and called as such:
# obj = NumberContainers()
# obj.change(index,number)
# param_2 = obj.find(number)