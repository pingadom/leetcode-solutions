from threading import Semaphore,Event

class FizzBuzz:
    def __init__(self, n: int):
        self.n = n
        self.fizz_sem = Semaphore(0)
        self.buzz_sem = Semaphore(0)
        self.fizzbuzz_sem = Semaphore(0)
        self.num_sem = Semaphore(1)

    def signal_next(self, i):
        if i % 15 == 0:
            self.fizzbuzz_sem.release()
        elif i % 3 == 0:
            self.fizz_sem.release()
        elif i % 5 == 0:
            self.buzz_sem.release()
        else:
            self.num_sem.release()

    # printFizz() outputs "fizz"
    def fizz(self, printFizz):
        for i in range(1, self.n + 1):
            if i % 3 == 0 and i % 5 != 0:
                self.fizz_sem.acquire()
                printFizz()
                self.signal_next(i + 1)
    	

    # printBuzz() outputs "buzz"
    def buzz(self, printBuzz: 'Callable[[], None]') -> None:
        for i in range(1, self.n + 1):
            if i % 5 == 0 and i % 3 != 0:
                self.buzz_sem.acquire()
                printBuzz()
                self.signal_next(i + 1)
    	

    # printFizzBuzz() outputs "fizzbuzz"
    def fizzbuzz(self, printFizzBuzz: 'Callable[[], None]') -> None:
        for i in range(1, self.n + 1):
            if i % 5 == 0 and i % 3 == 0:
                self.fizzbuzz_sem.acquire()
                printFizzBuzz()
                self.signal_next(i + 1)
        

    # printNumber(x) outputs "x", where x is an integer.
    def number(self, printNumber: 'Callable[[int], None]') -> None:
        for i in range(1, self.n + 1):
            if i % 5 != 0 and i % 3 != 0:
                self.num_sem.acquire()
                printNumber(i)
                self.signal_next(i + 1)
        