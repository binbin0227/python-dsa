class DNode:
    def __init__(self, data=None):
        self.data = data
        self.prior = None
        self.next = None

    def __str__(self):
        return str(self.data)


class DoubleLinkNode:
    def __init__(self):
        # 头指针head指向头结点
        self.head = DNode(None)

    def __iter__(self):
        curr = self.head.next
        while curr:
            yield curr.data
            curr = curr.next

    # 取值
    def get_elem(self, i):
        for index, element in enumerate(self):
            if index == i - 1:
                return element
        raise Exception("位置不合法")

    # 查找
    def locate_elem(self, e):
        for p in self:
            if e == p.data:
                return p
        return None
    
    # 插入
    def list_insert(self, i, e):
        if i ==1:
            s=DNode(e)
            s.next=self.head.next
            s.prior=self.head
            self.head.next.prior=s
            self.head.next=s
            return
        for index,p in enumerate(self):
            if index == i - 2:
                s=DNode(e)
                s.next = p.next
                s.prior = p
                p.next.prior = s
                p.next = s
                return
        raise Exception("位置不合法")
    
        
    # 插入
    def list_insert(self, i, e):
        for index,p in enumerate(self):
            if index == i - 2:
                s=DNode(e)
                s.next = p.next
                s.prior = p
                p.next = s
                if s.next is not None:
                    p.next.prior = s
                return
        raise Exception("位置不合法")