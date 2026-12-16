from collections import defaultdict

class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        prefix_sum = defaultdict(int)
        prefix_sum[0] = 1
        count = 0
        cur_sum = 0

        for num in nums:
            cur_sum += num
            count += prefix_sum[cur_sum - goal]
            prefix_sum[cur_sum] += 1

        return count