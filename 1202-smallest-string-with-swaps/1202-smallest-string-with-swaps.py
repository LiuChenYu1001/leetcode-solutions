from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        size = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        def union(a, b):
            ra, rb = find(a), find(b)

            if ra == rb:
                return

            if size[ra] < size[rb]:
                ra, rb = rb, ra

            parent[rb] = ra
            size[ra] += size[rb]

        for a, b in pairs:
            union(a, b)

        group = defaultdict(list)

        for i in range(n):
            group[find(i)].append(i)

        ans = list(s)

        for index in group.values():
            char = sorted(s[i] for i in index)

            for i, ch in zip(index, char):
                ans[i] = ch

        return "".join(ans)