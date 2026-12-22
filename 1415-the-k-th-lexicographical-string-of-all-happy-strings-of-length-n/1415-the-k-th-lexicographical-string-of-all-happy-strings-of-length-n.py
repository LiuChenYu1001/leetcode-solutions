class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        ans = []
        path = []

        def backtrack():
            if len(path) == n:
                ans.append("".join(path))
                return

            for ch in "abc":
                if path and path[-1] == ch:
                    continue

                path.append(ch)
                backtrack()
                path.pop()

        backtrack()

        return ans[k - 1] if len(ans) >= k else ""