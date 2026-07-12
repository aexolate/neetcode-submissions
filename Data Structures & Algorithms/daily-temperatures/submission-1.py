class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
        for i, v in enumerate(temperatures):
            while len(stack) > 0 and v > stack[-1][0]:
                _, s_i = stack.pop()
                res[s_i] = i - s_i

            stack.append((v, i))
        return res