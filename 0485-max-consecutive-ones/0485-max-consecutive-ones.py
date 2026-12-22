class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        max_len = cur_len = 0

        for num in nums:
            if num == 1:
                cur_len += 1
                max_len = max(max_len, cur_len)
            else:
                cur_len = 0

        return max_len