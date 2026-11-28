from threading import Semaphore, Barrier

class H2O:
    def __init__(self):
        self.h = Semaphore(2)
        self.o = Semaphore(1)
        self.barrier = Barrier(3)


    def hydrogen(self, releaseHydrogen: 'Callable[[], None]') -> None:

        self.h.acquire()
        
        
        # releaseHydrogen() outputs "H". Do not change or remove this line.
        releaseHydrogen()

        self.barrier.wait()

        self.h.release()



    def oxygen(self, releaseOxygen: 'Callable[[], None]') -> None:
        self.o.acquire()
        # releaseOxygen() outputs "O". Do not change or remove this line.
        
        releaseOxygen()

        self.barrier.wait()

        self.o.release()