class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        n = len(s)

        def count(s):
            ans = 0
            vowels = {'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'}

            for ch in s:
                if ch in vowels:
                    ans += 1

            return ans

        return count(s[:n // 2]) == count(s[n // 2:])