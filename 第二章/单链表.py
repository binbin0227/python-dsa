class SNode:
    def __init__(self, data=None):
        self.data = data
        self.next = None

    def __str__(self):
        return str(self.data)


class SingleLinkList:
    def __init__(self):
        # 头指针head指向头结点
        self.head = SNode(None)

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
        # 特殊处理：位序为1，前驱是 self.head
        if i == 1:
            s = SNode(e)
            s.next = self.head.next
            self.head.next = s
            return
        # 其他位置：寻找位序为 i-1 的结点 (index 为 i-2)
        for index, p in enumerate(self):
            if index == i - 2:
                s = SNode(e)
                s.next = p.next
                p.next = s
                return
        raise Exception("位置不合法")

    # 删除
    def list_delete(self, i):
        if i == 1:
            self.head.next = self.head.next.next
            return
        for index, p in enumerate(self):
            if index == i - 2:
                p.next = p.next.next
                return
        raise Exception("位置不合法")

    # 前插法
    def create_list_h(self, l_data: list):
        for data in l_data:
            p = SNode(data)
            p.next = self.head.next
            self.head.next = p

    # 后插法
    def create_list_r(self, l_data: list):
        r = self.head
        for data in l_data:
            p = SNode(data)
            r.next = p
            r = r.next

    # 有序单链表的合并
    def merge_list(la,lb):
        pa,pb=la.head.next,lb.head.next
        lc=la.head
        pc=lc
        while pa and pb:
            if pa.data <= pb.data:
                pc.next=pa
                pc = pa
                pa = pa.next
            else:
                pc.next=pb
                pc = pb
                pb = pb.next
        if pa:
            pc.next = pa
        else:
            pc.next=pb
        return lc