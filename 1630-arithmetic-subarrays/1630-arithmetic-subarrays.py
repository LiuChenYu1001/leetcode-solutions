class Solution:
    def checkArithmeticSubarrays(self, nums: list[int], l: list[int], r: list[int]) -> list[bool]:
        ans = []
        n = len(l)

        for i in range(n):
            arr = nums[l[i]:r[i] + 1]
            arr.sort()

            diff = arr[1] - arr[0]
            is_arithmetic = True

            for j in range(2, len(arr)):
                if arr[j] - arr[j - 1] != diff:
                    is_arithmetic = False
                    break
                
            ans.append(is_arithmetic)

        return ans