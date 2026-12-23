import math
class Solution(object):
    def evalRPN(self, tokens):
        """
        :type tokens: List[str]
        :rtype: int
        """
        stack = []
        operands = set(["+", "-", "/", "*"])
        for i in range(len(tokens)):
            if tokens[i] not in operands:
                stack.append(int(tokens[i]))
                continue
            if tokens[i] == "+":
                op_2 = stack.pop()
                op_1 = stack.pop()
                stack.append(op_1+op_2)
            elif tokens[i] == "-":
                op_2 = stack.pop()
                op_1 = stack.pop()
                stack.append(op_1-op_2)
            elif tokens[i] == "*":
                op_2 = stack.pop()
                op_1 = stack.pop()
                stack.append(op_1*op_2)
            elif tokens[i] == "/":
                op_2 = stack.pop()
                op_1 = stack.pop()
                stack.append(int(op_1/op_2))
        res = stack.pop()
        return res
        