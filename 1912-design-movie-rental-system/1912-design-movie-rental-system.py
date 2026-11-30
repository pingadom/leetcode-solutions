from collections import defaultdict
from sortedcontainers import SortedList

class MovieRentingSystem:

    def __init__(self, n: int, entries: list[list[int]]):
        self.movies = defaultdict(SortedList)
        self.rented_movies = SortedList()
        self.prices = {}

        for shop, movie, price in entries:
            self.movies[movie].add((price, shop))
            self.prices[(movie, shop)] = price

    def search(self, movie: int) -> list[int]:
        return [shop for price, shop in self.movies[movie][:5]]

    def rent(self, shop: int, movie: int) -> None:
        price = self.prices[(movie, shop)]

        self.movies[movie].remove((price, shop))
        self.rented_movies.add((price, shop, movie))

    def drop(self, shop: int, movie: int) -> None:
        price = self.prices[(movie, shop)]

        self.rented_movies.remove((price, shop, movie))
        self.movies[movie].add((price, shop))

    def report(self) -> list[list[int]]:
        return [[shop, movie] 
                for price, shop, movie in self.rented_movies[:5]]