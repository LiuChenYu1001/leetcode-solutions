class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        ans = 0
        n = len(s)

        for i, ch in enumerate(s):
            prev = last.get(ch, -1)
            ans += (i - prev) * (n - i)
            last[ch] = i

        return ans