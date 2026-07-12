class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        val_stack = []

        for t in tokens:
            if t in {'+', '-', '*', '/'}:
                v1 = val_stack.pop()
                v2 = val_stack.pop()
                if t == '+':
                    val_stack.append(v1 + v2)
                elif t == '*':
                    val_stack.append(v1 * v2)
                elif t == '-':
                    val_stack.append(v2 - v1)
                elif t == '/':
                    val_stack.append(int(v2 / v1))
            else:
                val_stack.append(int(t))

            print(val_stack, t)

        return val_stack[-1]