class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleet = currTime = 0
        cars = [(position[i], speed[i]) for i in range(len(position))]
        for pos, speed in sorted(cars, reverse=True):
            dest_time = (target-pos) / speed
            if dest_time > currTime:
                fleet += 1
                currTime = dest_time
        return fleet
        
        