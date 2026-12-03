from collections import defaultdict, deque

class Solution:
    def sortItems(self, n: int, m: int, group: List[int],
                  beforeItems: List[List[int]]) -> List[int]:

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = defaultdict(list)
        group_graph = defaultdict(list)

        item_indegree = [0] * n
        group_indegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:

                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree):
            queue = deque(
                i for i in range(len(indegree))
                if indegree[i] == 0
            )
            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbour in graph[node]:
                    indegree[neighbour] -= 1

                    if indegree[neighbour] == 0:
                        queue.append(neighbour)

            if len(result) != len(indegree):
                return []

            return result

        item_order = topo_sort(item_graph, item_indegree)
        group_order = topo_sort(group_graph, group_indegree)

        if not item_order or not group_order:
            return []

        grouped_items = defaultdict(list)

        for item in item_order:
            grouped_items[group[item]].append(item)

        result = []

        for g in group_order:
            result.extend(grouped_items[g])

        return result