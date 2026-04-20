# t3.4 试编写算法，对以后缀形式表示的算术表达式求值。
# (注：后缀表达式也叫逆波兰表达式，即操作符在操作数之后的表达式)
from 顺序栈 import *


def evaluate_postfix(expression: str):
    s = SqStack()
    tokens = expression.split(" ")
    for char in tokens:
        if char.isdigit():
            s.push(int(char))
        else:
            b = s.pop()
            a = s.pop()
            if char == "+":
                result = a + b
            elif char == "-":
                result = a - b
            elif char == "*":
                result = a * b
            elif char == "/":
                result = a / b
            s.push(result)
    return s.pop()
print(evaluate_postfix("7 8 9 * +"))
