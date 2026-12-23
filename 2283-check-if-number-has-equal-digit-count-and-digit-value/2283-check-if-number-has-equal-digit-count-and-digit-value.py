from collections import Counter

class Solution:
    def digitCount(self, num: str) -> bool:
        count = Counter(num)

        for i, ch in enumerate(num):
            expect = int(ch)
            actual = count[str(i)]

            if expect != actual:
                return False

        return True