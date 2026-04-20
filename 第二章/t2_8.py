from 第二章.ListBase import *


class t2_8(SequenceList):
    def delete_elem(self, item):
        """删除顺序表中所有值为 item 的元素（时间 O(n)，空间 O(1)）"""
        # •	思路：双指针（快慢指针）。
        # •	这就是我之前提到的：用 $k$ 记录不等于 item 的元素个数。
        # •	遍历数组，只要 elem[i] != item，就执行 elem[k] = elem[i]; k++。
        # •	最后 length = k。
        k = 0
        for i in range(self.length):
            if self.elem[i] != item:
                self.elem[k] = self.elem[i]
                k += 1
        self.length = k
