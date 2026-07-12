class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        tuples = sorted(zip(position, speed), reverse=True)
        stack = []

        for p, s in tuples:
            time = (target - p) / s
            stack.append(time)

            # this car needs less time than car infront
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()

        return len(stack)
        