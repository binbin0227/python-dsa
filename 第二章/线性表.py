class SequenceList:
    def __init__(self, maxsize=10):
        self.maxsize = maxsize
        self.length = 0
        self.elem = [None] * self.maxsize

    # 返回第i个元素
    def get_elem(self, i):
        if 1 <= i <= self.length:
            return self.elem[i - 1]
        raise Exception("位置不合法")

    # 查找元素e的序号
    def locate_elem(self, e):
        for index, element in enumerate(self.elem[: self.length]):
            if e == element:
                return index + 1
        raise Exception("元素不存在")

    # 在序号i插入元素e
    def list_insert(self, i, e):
        if self.length >= len(self.elem):
            raise Exception("空间已满")
        if i < 1 or i > self.length + 1:
            raise Exception("位置不合法")
        for index in range(self.length - 1, i - 2, -1):
            self.elem[index + 1] = self.elem[index]
        self.elem[i - 1] = e
        self.length += 1

    # 删除序号i的元素
    def delete_elem(self, i):
        if i < 1 or i > self.length:
            raise Exception("位置不合法")
        for index in range(i, self.length):
            self.elem[index - 1] = self.elem[index]
        self.length -= 1

    def display(self):
        print("当前顺序表内容:", self.elem[: self.length])

    # 将在线性表lb中但不在线性表la中的元素插入到la中
    def merge_list(la, lb):
        m = len(la)
        for p in lb:
            if la.locate_elem(p.data) is not None:
                m += 1
                la.list_insert(m, p.data)
        return

    # 合并顺序有序表la,lb->lc
    def merge_list_sq(la, lb):
        lc = SequenceList()
        i,j,k=1,1,1
        while i<=len(la) and j <= len(lb):
            if la.get_elem(i) < lb.get_elem(j):
                lc.list_insert(k,la.get_elem(i))
                i+=1
            elif la.get_elem(i) == lb.get_elem(j):
                lc.list_insert(k,la.get_elem(i))
                i+=1
                j+=1
            else:
                lc.list_insert(k,lb.get_elem(j))
                j+=1
            k+=1
        while i<=len(la):
            lc.list_insert(k,la.get_elem(i))
            i+=1
            k+=1
        while j<=len(lb):
            lc.list_insert(k,lb.get_elem(j))
            j+=1
            k+=1
        return lc


a = SequenceList(10)
a.list_insert(1, "wfb")
a.list_insert(2, "zyp")
a.display()
