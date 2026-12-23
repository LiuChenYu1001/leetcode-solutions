from collections import Counter

class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        count = Counter(nums)
        ans = []

        for num in count.keys():
            if count[num] == 2:
                ans.append(num)

        return sorted(ans)