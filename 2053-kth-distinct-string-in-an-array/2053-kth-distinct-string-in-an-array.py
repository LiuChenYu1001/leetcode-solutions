from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = Counter(arr)
        tem = 0

        for s in arr:
            if count[s] == 1:
                tem += 1

            if tem == k:
                return s

        return ""