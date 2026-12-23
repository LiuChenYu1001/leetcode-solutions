class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        count = s.count(letter)
        n = len(s)

        return int((count / n) * 100)