class Solution:
    def garbageCollection(self, garbage: list[str], travel: list[int]) -> int:
        ans = 0
        last = {}

        for i, item in enumerate(garbage):
            ans += len(item)

            for ch in item:
                last[ch] = i

        prefix = [0]

        for t in travel:
            prefix.append(prefix[-1] + t)

        for i in last.values():
            ans += prefix[i]

        return ans