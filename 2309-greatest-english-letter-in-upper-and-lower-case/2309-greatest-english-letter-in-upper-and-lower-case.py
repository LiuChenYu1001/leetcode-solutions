class Solution:
    def greatestLetter(self, s: str) -> str:
        lower = [False] * 26
        upper = [False] * 26
        ans = []

        for ch in s:
            if "a" <= ch <= "z":
                lower[ord(ch) - ord("a")] += 1
            elif "A" <= ch <= "Z":
                upper[ord(ch) - ord("A")] += 1

        for i in range(26):
            if lower[i] and upper[i]:
                ans.append(chr(i + ord("A")))

        return max(ans) if ans != [] else ""