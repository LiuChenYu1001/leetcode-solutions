class Solution:
    def minimumRefill(self, plants: list[int], capacityA: int, capacityB: int) -> int:
        left, right = 0, len(plants) - 1
        waterA, waterB = capacityA, capacityB
        ans = 0

        while left < right:
            if waterA < plants[left]:
                ans += 1
                waterA = capacityA
            
            if waterB < plants[right]:
                ans += 1
                waterB = capacityB

            waterA -= plants[left]
            waterB -= plants[right]

            left += 1
            right -= 1

        if left == right:
            if max(waterA, waterB) < plants[left]:
                ans += 1

        return ans