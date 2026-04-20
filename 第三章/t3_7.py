# 设循环队列存储在一维数组 data[M] 中，且队列非空时 front 指向队头元素，
# rear 指向队尾元素的下一个位置。利用增加标记 tag 的方法来区分队列的“空”和“满”。试编写入队和出队算法。
def enqueue(self, e):
    if self.tag == 1 and self.rear == self.front:
        raise Exception("队列已满")
    self.elem[self.rear] = e
    self.rear = (self.rear + 1) % self.length
    self.tag = 1

def dequeue(self):
    if self.rear == self.front and self.tag == 0:
        raise Exception("队列已空")
    p = self.front
    self.front = (self.front + 1) % self.length
    self.tag = 0
    return self.elem[p]
