class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        def can_divide(num):
            x = num

            while x:
                digit = x % 10

                if digit == 0 or num % digit != 0:
                    return False

                x //= 10

            return True

        ans = []

        for num in range(left, right + 1):
            if can_divide(num):
                ans.append(num)

        return ans