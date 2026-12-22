from collections import deque

class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        q = deque([[0]])
        n = len(graph)
        ans = []

        while q:
            path = q.popleft()
            node = path[-1]

            if node == n - 1:
                ans.append(path)
            else:
                for nei in graph[node]:
                    q.append(path + [nei])

        return ans