class SqQueue:
    # 队满时仍然有一个空格子
    def __init__(self, maxsize=100):
        self.elem = [None] * maxsize
        self.front = self.rear = 0
        self.queue_size = maxsize

    def __len__(self):
        return (self.rear - self.front + self.queue_size) % self.queue_size

    def en_queue(self, e):
        """入队"""
        if (self.rear + 1) % self.queue_size == self.front:
            raise Exception("队列已满")
        self.elem[self.rear] = e
        self.rear = (self.rear + 1) % self.queue_size

    def de_queue(self):
        """出队"""
        if self.rear == self.front:
            raise Exception("队列已空")
        e = self.elem[self.front]
        self.front = (self.front + 1) % self.queue_size
        return e

    def get_head(self):
        if self.rear == self.front:
            raise Exception("队列已空")
        return self.elem[self.front]