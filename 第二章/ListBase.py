# ==========================================
# 节点定义区
# ==========================================

class LNode:
    def __init__(self, data=None):
        self.data = data
        self.next = None
    def __str__(self):
        return str(self.data)

class DLNode:
    def __init__(self, data=None):
        self.data = data
        self.prior = None
        self.next = None
    def __str__(self):
        return str(self.data)

# ==========================================
# 结构定义区
# ==========================================

class SequenceList:
    """1. 顺序表"""
    def __init__(self, maxsize=100):
        self.maxsize = maxsize
        self.length = 0
        self.elem = [None] * maxsize

    def __iter__(self):
        for i in range(self.length):
            yield self.elem[i]

    def build(self, arr):
        self.length = min(len(arr), self.maxsize)
        for i in range(self.length):
            self.elem[i] = arr[i]
        return self

    def get_elem(self, i):
        """取第 i 个元素的值"""
        if 1 <= i <= self.length:
            return self.elem[i-1]
        return None

    def locate_elem(self, e):
        """查找值为 e 的元素序号"""
        for i in range(self.length):
            if self.elem[i] == e: return i + 1
        return 0

    def list_insert(self, i, e):
        """在第 i 个位置插入 e"""
        if self.length >= self.maxsize or i < 1 or i > self.length + 1: return False
        for j in range(self.length, i - 1, -1):
            self.elem[j] = self.elem[j-1]
        self.elem[i-1] = e
        self.length += 1
        return True

    def list_delete(self, i):
        """删除第 i 个位置的元素"""
        if i < 1 or i > self.length: return False
        for j in range(i, self.length):
            self.elem[j-1] = self.elem[j]
        self.length -= 1
        return True

    def display(self):
        print(f"SequenceList: {list(self)}")


class SingleLinkList:
    """2. 单链表 (带头结点)"""
    def __init__(self):
        self.head = LNode(None)

    def __iter__(self):
        curr = self.head.next
        while curr:
            yield curr.data
            curr = curr.next

    def build(self, arr):
        curr = self.head
        for val in arr:
            curr.next = LNode(val)
            curr = curr.next
        return self

    def get_elem(self, i):
        """获取第 i 个节点的数据"""
        p, j = self.head.next, 1
        while p and j < i:
            p = p.next
            j += 1
        return p.data if p else None

    def locate_elem(self, e):
        """返回值为 e 的节点序号"""
        p, j = self.head.next, 1
        while p:
            if p.data == e: return j
            p = p.next
            j += 1
        return 0

    def list_insert(self, i, e):
        """在第 i 个位置插入 e"""
        p, j = self.head, 0
        while p and j < i - 1:
            p = p.next
            j += 1
        if not p: return False
        s = LNode(e)
        s.next = p.next
        p.next = s
        return True

    def list_delete(self, i):
        """删除第 i 个节点"""
        p, j = self.head, 0
        while p.next and j < i - 1:
            p = p.next
            j += 1
        if not p.next: return False
        p.next = p.next.next
        return True

    def display(self):
        print("SingleLinkList: " + " -> ".join(map(str, self)) + " -> None")


class CircularLinkList(SingleLinkList):
    """3. 单向循环链表 (带头结点)"""
    def __init__(self):
        self.head = LNode(None)
        self.head.next = self.head

    def __iter__(self):
        curr = self.head.next
        while curr != self.head:
            yield curr.data
            curr = curr.next

    def build(self, arr):
        curr = self.head
        for val in arr:
            curr.next = LNode(val)
            curr = curr.next
        curr.next = self.head
        return self

    def list_insert(self, i, e):
        p, j = self.head, 0
        # 寻找第 i-1 个节点，注意循环终止条件
        while p.next != self.head and j < i - 1:
            p = p.next
            j += 1
        s = LNode(e)
        s.next = p.next
        p.next = s
        return True

    def display(self):
        print("CircularLinkList: " + " -> ".join(map(str, self)) + " -> (Back to Head)")


class DoubleLinkList:
    """4. 双向循环链表 (带头结点)"""
    def __init__(self):
        self.head = DLNode(None)
        self.head.next = self.head
        self.head.prior = self.head

    def __iter__(self):
        curr = self.head.next
        while curr != self.head:
            yield curr.data
            curr = curr.next

    def build(self, arr):
        curr = self.head
        for val in arr:
            s = DLNode(val)
            s.next = curr.next
            s.prior = curr
            curr.next.prior = s
            curr.next = s
            curr = s
        return self

    def list_insert(self, i, e):
        p, j = self.head, 0
        while p.next != self.head and j < i - 1:
            p = p.next
            j += 1
        s = DLNode(e)
        s.next = p.next
        s.prior = p
        p.next.prior = s
        p.next = s
        return True

    def list_delete(self, i):
        p, j = self.head.next, 1
        while p != self.head and j < i:
            p = p.next
            j += 1
        if p == self.head: return False
        p.prior.next = p.next
        p.next.prior = p.prior
        return True

    def display(self):
        print("DoubleLinkList: " + " <-> ".join(map(str, self)) + " <-> (Head)")