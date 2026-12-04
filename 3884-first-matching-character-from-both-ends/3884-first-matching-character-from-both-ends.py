class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        p1,p2 = 0,len(s)-1
        while p2 >= p1:
            if s[p2] == s[p1]:
                return p1
            p1+=1
            p2-=1
        return -1
        