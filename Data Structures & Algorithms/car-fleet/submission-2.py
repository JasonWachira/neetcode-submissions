class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 0
        stack = []
        cars = sorted(zip(position, speed), reverse=True)
        for p, s in cars:
            time = (target-p) / s
            stack.append(time)
            if len(stack) >= 2:
                if stack[-1] <= stack[-2]:
                    stack.pop()
        return(len(stack))