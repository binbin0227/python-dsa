from 第二章.ListBase import *


class t2_1(SingleLinkList):
    @staticmethod
    def reverse_SLList_1(l: SingleLinkList):
        """将链表中所有结点的链接方向“原地”逆转（空间 O(1)）"""
        #三指针法
        curr = l.head.next
        pre = None
        while curr:
            n = curr.next
            curr.next = pre
            pre = curr
            curr = n
        l.head.next = pre
        return l
    
    @staticmethod
    def reverse_SLList_2(l: SingleLinkList):
        """将链表中所有结点的链接方向“原地”逆转（空间 O(1)）"""
        #前插法
        curr = l.head.next
        l.head.next = None
        while curr:
            old_first = l.head.next
            n = curr.next
            curr.next = old_first
            l.head.next = curr
            curr = n
        return l