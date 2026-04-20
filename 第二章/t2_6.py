from 第二章.ListBase import *


class t2_6(SingleLinkList):
    @staticmethod
    def search_max_value(l: SingleLinkList):
        """一趟遍历确定单链表中值最大的结点"""
        # •	思路：打擂台法。
        # •	初始化 max_p = head.next。
        # •	遍历链表，若当前节点 p.data > max_p.data，更新 max_p = p。
        # •	遍历结束，max_p 即为所求。
        p = l.head
        curr_location = 0
        max_value_location = 0
        value = l.head.next.data
        while p.next:
            curr_location += 1
            p = p.next
            if p.data > value:
                value = p.data
                max_value_location = curr_location
        return max_value_location
