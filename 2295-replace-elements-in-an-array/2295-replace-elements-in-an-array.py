class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        idx = {}

        for i, num in enumerate(nums):
            idx[num] = i

        for operation in operations:
            if operation[0] in idx:
                pos = idx[operation[0]]
                nums[pos] = operation[1]
                idx[operation[1]] = pos

        return nums