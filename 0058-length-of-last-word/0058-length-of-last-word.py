class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        foo = s.split()
        return(len(foo[-1]))