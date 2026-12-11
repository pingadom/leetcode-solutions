class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        from math import factorial

        available = list(range(1, n + 1))
        result = []
        k -= 1

        while available:
            block = factorial(len(available) - 1)

            index = k // block
            k = k % block

            result.append(str(available.pop(index)))

        return "".join(result)


'''class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        s = set(range(1, n + 1))
        permutations = []

        def perm(s, l):
            if not s:
                permutations.append("".join(map(str, l)))
                return

            for i in sorted(s):
                s.remove(i)
                perm(s, l + [i])
                s.add(i)

        perm(s, [])
        return permutations[k - 1]'''