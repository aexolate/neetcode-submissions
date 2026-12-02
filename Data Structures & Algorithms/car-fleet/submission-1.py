class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # sort by descending position
        cars = sorted(zip(position, speed))

        prev_fleet_t_end = 0
        fleets = 0

        while len(cars) > 0:
            car = cars.pop()
            t_end = (target - car[0]) / car[1]

            if t_end > prev_fleet_t_end:
                fleets += 1
                prev_fleet_t_end = t_end

        return fleets



