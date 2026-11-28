from collections import defaultdict
import heapq

class FoodRatings:

    def __init__(self, foods: list[str], cuisines: list[str], ratings: list[int]):
        self.cuisines = defaultdict(list)
        self.out = set()
        self.food_rating = {}
        z = zip(foods,cuisines,ratings)
        for f,c,r in z:
            heapq.heappush(self.cuisines[c],(-r,f))
            self.food_rating[f] = (r,c)

    def changeRating(self, food: str, newRating: int) -> None:
        if (-newRating,food) in self.out:
            self.out.remove((-newRating,food))
        r,c = self.food_rating[food]
        self.out.add((-r,food))
        self.food_rating[food] = (newRating,c)
        heapq.heappush(self.cuisines[c],(-newRating,food))

    def highestRated(self, cuisine: str) -> str:
        while self.cuisines[cuisine]:
            if self.cuisines[cuisine][0] in self.out:
                heapq.heappop(self.cuisines[cuisine])
            else:
                break

        return self.cuisines[cuisine][0][1] 
        


# Your FoodRatings object will be instantiated and called as such:
# obj = FoodRatings(foods, cuisines, ratings)
# obj.changeRating(food,newRating)
# param_2 = obj.highestRated(cuisine)