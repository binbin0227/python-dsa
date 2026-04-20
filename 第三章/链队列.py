class QueueNode:
    def __init__(self, data=None):
        self.data = data
        self.next = None

    def __str__(self):
        return str(self.data)


class LinkQueue:
    def __init__(self):
        self.front = QueueNode()
        self.rear = self.front

    def en_queue(self, e):
        """入队"""
        p = QueueNode(e)
        self.rear.next = p
        self.rear = p

    def de_queue(self):
        """出队"""  # 要考虑最后一个元素被删
        if self.rear == self.front:
            raise Exception("队列已空")
        p = self.front.next
        self.front.next = p.next
        if self.rear == p:
            self.rear = self.front
        return p.data

    def get_head(self):
        """取队头元素"""
        if self.rear == self.front:
            raise Exception("队列已空")
        return self.front.next.data
