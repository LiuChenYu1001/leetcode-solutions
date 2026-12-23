class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        def can_divide(num):
            for ch in str(num):
                if int(ch) == 0 or num % int(ch) != 0:
                    return False

            return True

        ans = []

        for num in range(left, right + 1):
            if can_divide(num):
                ans.append(num)

        return ans