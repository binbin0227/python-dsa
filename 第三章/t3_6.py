# 假设以带头结点的循环链表表示队列，并且只设一个指针指向队尾元素结点（注意：不设头指针），
# 试编写相应的置空队列、判断队列是否为空、入队和出队等算法。
class QueueNode:
    def __init__(self, data=None):
        self.data = data
        self.next = None

    def __str__(self):
        return str(self.data)


class t3_6:
    def __init__(self):
        self.rear = QueueNode()
        self.rear.next = self.rear

    def is_empty(self):
        return self.rear.next == self.rear

    def clear_queue(self):
        """置空队列"""
        self.rear = QueueNode()
        self.rear.next = self.rear

    def en_queue(self, e):
        p = QueueNode(e)
        p.next = self.rear.next
        self.rear.next = p
        self.rear = p

    def de_queue(self):
        if self.is_empty():
            raise Exception("队列已空")
        p = self.rear.next.next
        self.rear.next.next = self.rear.next.next.next
        if p == self.rear:
            self.rear = self.rear.next
        return p.data
