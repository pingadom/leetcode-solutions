class Solution:
    def addBinary(self, a: str, b: str) -> str:
        stack = []
        tsum = int(a,2) + int(b,2)
        if tsum == 0:
            return "0"
        while tsum > 0:
            stack.append(str(tsum%2))
            tsum //= 2
        stack = stack[::-1]
        
        while stack and stack[0] == "0":
            stack.pop()
        
        return "".join(stack)