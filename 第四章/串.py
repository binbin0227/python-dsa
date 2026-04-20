class SString:
    def __init__(self, maxsize):
        self.ch = [None] * maxsize
        self.length = 0
class SNode:
    def __init__(self,data):
        self.data = data
        self.next = None
    def __str__(self):
        return str(self.data)
class LString:
    def __init__(self):
        self.front = None
        self.rear = self.front