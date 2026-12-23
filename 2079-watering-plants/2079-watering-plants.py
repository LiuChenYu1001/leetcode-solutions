class Solution:
    def wateringPlants(self, plants: list[int], capacity: int) -> int:
        water = capacity
        ans = 0

        for i, plant in enumerate(plants):
            if water < plant:
                ans += 2 * i + 1
                water = capacity
            else:
                ans += 1

            water -= plant

        return ans