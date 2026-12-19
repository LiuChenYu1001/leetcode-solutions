class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(words)

        for k in range(n):
            if "".join(words[:k + 1]) == s:
                return True

        return False