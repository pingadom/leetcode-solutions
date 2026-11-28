class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


class MyCircularQueue:

    def __init__(self, k: int):
        self.k = k
        self.len = 0
        self.front = None
        self.back = None

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False

        node = Node(value)

        if self.isEmpty():
            self.front = node
        else:
            self.back.next = node

        self.back = node
        self.len += 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False

        self.front = self.front.next
        self.len -= 1

        if self.isEmpty():
            self.back = None

        return True

    def Front(self) -> int:
        return self.front.val if self.front else -1

    def Rear(self) -> int:
        return self.back.val if self.back else -1

    def isEmpty(self) -> bool:
        return self.len == 0

    def isFull(self) -> bool:
        return self.len == self.k
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()

'''class MyCircularQueue:

    def __init__(self, k: int):
        self. k = k
        self.q = [-1]*k
        self.front = 0
        self.back = 0

    def enQueue(self, value: int) -> bool:
        print(self.front,self.back,self.q)
        if not self.isFull():
            self.q[self.back] = value
            self.back = (self.back + 1)%self.k
            return True
        else:
            return False

    def deQueue(self) -> bool:
        if not self.isEmpty():
            self.q[self.front] = -1
            self.front = (self.front+1)%self.k
            return True
        else:
            return False

    def Front(self) -> int:
        if self.isEmpty():
            return -1
        return self.q[self.front]
        
    def Rear(self) -> int:
        if self.isEmpty():
            return -1
        return self.q[self.back-1]
        
    def isEmpty(self) -> bool:
        return self.q[self.front] == -1

    def isFull(self) -> bool:
        return self.front == self.back and self.q[self.front] != -1
'''