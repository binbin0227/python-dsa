from 第二章.ListBase import *


class t2_1(SingleLinkList):
    @staticmethod
    def merge_SLList_sq(la: SingleLinkList, lb: SingleLinkList):
        """两个递增有序链表合并为一个递增有序链表（去重）"""
        #         •	思路：双指针归并。
        # •	设定两个指针 pa, pb 分别指向 A 和 B 的首元结点。
        # •	比较 pa.data 和 pb.data：
        # o	谁小，就将谁接入结果链表，指针后移。
        # o	关键点（去重）：如果 pa.data == pb.data，只取其中一个接入结果表，另一个节点必须 free（释放）掉，且两个指针同时后移。
        # •	利用 A 的头结点作为结果表的头。
        pa = la.head.next
        pb = lb.head.next
        la.head.next = None
        pre = la.head
        while pa and pb:
            if pa.data < pb.data:
                pre.next = pa
                pre = pre.next
                pa = pa.next
            elif pa.data == pb.data:
                pre.next = pa
                pre = pre.next
                pa = pa.next
                pb = pb.next
            else:
                pre.next = pb
                pre = pre.next
                pb = pb.next
        if pa:
            pre.next = pa
        else:
            pre.next = pb
        return la
