class SqStack:
    def __init__(self, maxsize=100):
        self.elem = [None] * maxsize
        self.top, self.base = 0, 0
        self.stacksize = maxsize

    def push(self, e):
        """入栈"""
        if self.top - self.base == self.stacksize:
            raise Exception("栈空间已满")
        self.elem[self.top] = e
        self.top += 1

    def pop(self):
        """出栈（返回被删除的元素）"""
        if self.top == 0:
            raise Exception("栈已空")
        self.top -= 1
        return self.elem[self.top]
    def get_top(self):
        """取栈顶元素"""
        if self.top == 0:
            raise Exception("栈已空")
        return self.elem[self.top-1]