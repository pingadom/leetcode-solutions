from threading import Semaphore

class DiningPhilosophers:

    def __init__(self):
        self.forks = [Semaphore(1) for _ in range(5)]
        self.room = Semaphore(4)

    def wantsToEat(self,
                   philosopher,
                   pickLeftFork,
                   pickRightFork,
                   eat,
                   putLeftFork,
                   putRightFork):

        left = (philosopher + 1) % 5
        right = philosopher

        self.room.acquire()

        self.forks[left].acquire()
        pickLeftFork()

        self.forks[right].acquire()
        pickRightFork()

        eat()

        putLeftFork()
        self.forks[left].release()

        putRightFork()
        self.forks[right].release()

        self.room.release()