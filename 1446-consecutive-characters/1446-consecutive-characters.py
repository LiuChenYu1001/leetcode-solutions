class Solution:
    def maxPower(self, s: str) -> int:
        max_len = cur_len = 1
        prev = ""

        for ch in s:
            if ch == prev:
                cur_len += 1
                max_len = max(max_len, cur_len)
            else:
                cur_len = 1
                prev = ch

        return max_len