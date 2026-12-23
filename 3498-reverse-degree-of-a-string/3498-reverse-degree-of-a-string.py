class Solution:
    def reverseDegree(self, s: str) -> int:
        def degree(ch, i):
            return i * (26 - (ord(ch) - ord("a")))

        ans = 0
        n = len(s)

        for i in range(n):
            ans += degree(s[i], i + 1)

        return ans