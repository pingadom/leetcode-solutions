from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(list)
        degree = defaultdict(int)

        # 1. Construct graph and calculate net degrees
        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        # 2. Find starting vertex
        start = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start = node
                break

        # 3. Perform modified DFS
        stack = [start]
        path = []

        while stack:
            node = stack[-1]

            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())

        # 4. Reverse the path
        path.reverse()

        # 5. Convert vertices back into pairs
        return [[path[i], path[i + 1]]
                for i in range(len(path) - 1)]