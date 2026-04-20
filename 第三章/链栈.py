class StackNode:
    def __init__(self, data=None):
        self.data = data
        self.next = None

    def __str__(self):
        return str(self.data)


class LinkStack:
    def __init__(self):
        self.top = None

    def push(self, e):
        """入栈"""
        p = StackNode(e)
        p.next = self.top
        self.top = p

    def pop(self):
        """出栈"""
        if self.top is None:
            raise Exception("栈已空")
        e = self.top.data
        self.top = self.top.next
        return e

    def get_top(self):
        """取栈顶元素"""
        if self.top is None:
            raise Exception("栈已空")
        return self.top.data
