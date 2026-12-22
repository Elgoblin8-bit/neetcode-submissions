class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []
        acc = 0
        for token in tokens:
            # ["1","2","+","3","*","4","-"]
            if token == "+":
                opTwo = int(stack.pop())
                opOne = int(stack.pop())
                acc = opOne + opTwo
                stack.append(str(acc))
            elif token == "-":
                opTwo = int(stack.pop())
                opOne = int(stack.pop())
                acc = opOne - opTwo
                stack.append(str(acc))
            elif token == "*":
                opTwo = int(stack.pop())
                opOne = int(stack.pop())
                acc = opOne * opTwo
                stack.append(str(acc))
            elif token == "/":
                opTwo = int(stack.pop())
                opOne = int(stack.pop())
                acc = int(opOne / opTwo)
                stack.append(str(acc))
            else:
                stack.append(token)
        return int(stack.pop())
            
            
        