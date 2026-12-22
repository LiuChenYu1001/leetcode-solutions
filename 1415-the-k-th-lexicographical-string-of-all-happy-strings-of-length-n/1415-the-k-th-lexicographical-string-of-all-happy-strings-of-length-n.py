class Solution:
    def getHappyString(self, n: int, k: int) -> str:
        ans = []

        def dfs(path):
            if len(path) == n:
                ans.append(path[:])
                return

            for ch in "abc":
                if not path or path[-1] != ch:
                    dfs(path + ch)

        dfs("")

        return ans[k - 1] if k <= len(ans) else ""