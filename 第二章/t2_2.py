from 第二章.ListBase import *


class t2_1(SingleLinkList):
    @staticmethod
    def merge_SLList(la: SingleLinkList, lb: SingleLinkList):
        """两个非递减有序链表合并为一个非递增（逆序）有序链表"""
        #         •	思路：归并 + 头插法。
        # •	依然用双指针 pa, pb 遍历。
        # •	比较大小，取较小者。
        # •	关键点（逆置）：不要用尾插法，要用头插法将选出的节点插入结果表头结点之后。这样合并出来的链表自然就是逆序的。
        pa = la.head.next
        pb = lb.head.next
        la.head.next = None
        while pa and pb:
            if pa.data < pb.data:
                old_first = la.head.next
                new_first = pa
                pa = pa.next
            elif pa.data == pb.data:
                old_first = la.head.next
                new_first = pa
                pa = pa.next
                pb = pb.next
            else:
                old_first = la.head.next
                new_first = pb
                pb = pb.next
            la.head.next = new_first
            new_first.next = old_first
        while pa:
            old_first = la.head.next
            new_first = pa
            pa = pa.next
            la.head.next = new_first
            new_first.next = old_first
        while pb:
            old_first = la.head.next
            new_first = pb
            pb = pb.next
            la.head.next = new_first
            new_first.next = old_first
        return la
