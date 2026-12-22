class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        path = [0]
        ans = []
        n = len(graph)

        def dfs(node):
            if node == n - 1:
                ans.append(path[:])
                return

            for nei in graph[node]:
                path.append(nei)
                dfs(nei)
                path.pop()

        dfs(0)

        return ans