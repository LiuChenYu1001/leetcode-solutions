class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()

        if len(pattern) != len(words):
            return False

        map_a = {}
        map_b = {}

        for ch, word in zip(pattern, words):
            if ch in map_a and map_a[ch] != word:
                return False

            if word in map_b and map_b[word] != ch:
                return False

            map_a[ch] = word
            map_b[word] = ch

        return True