class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        ans = 0
        last = -2

        for i in range(n):
            if hamsters[i] != "H":
                continue

            if last == i - 1:
                continue

            if i + 1 < n and hamsters[i + 1] == ".":
                ans += 1
                last = i + 1

            elif i > 0 and hamsters[i - 1] == ".":
                ans += 1
                last = i - 1

            else:
                return -1

        return ans