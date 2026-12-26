class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = set()
        for item in bulbs:
            if item not in on:
                on.add(item)
            else:
                on.remove(item)
        
        f = list(on)
        f.sort()
        
        return f
        