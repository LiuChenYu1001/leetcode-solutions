class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0

        for i in range(n):
            cur_max = cur_min = nums[i]

            for j in range(i + 1, n):
                cur_max = max(cur_max, nums[j])
                cur_min = min(cur_min, nums[j])

                ans += cur_max - cur_min

        return ans