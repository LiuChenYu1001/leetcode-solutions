class Solution:
    def captureForts(self, forts: list[int]) -> int:
        left = -1
        ans = 0

        for right in range(len(forts)):
            if forts[right] != 0:
                if left != -1 and forts[left] != forts[right]:
                    ans = max(ans, right - left - 1)

                left = right

        return ans