class Solution:
    def captureForts(self, forts: list[int]) -> int:
        prev = count = ans = 0

        for num in forts:
            if num == 0:
                count += 1
            else:
                if prev * num == -1:
                    ans = max(ans, count)

                prev = num
                count = 0

        return ans