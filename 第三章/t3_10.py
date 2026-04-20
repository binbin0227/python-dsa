# 若以 f 为带头结点的单链表的头指针，试编写一个递归算法，
# 实现：求链表中的最大值。求链表中的结点个数。求所有结点数值的平均值。
def get_max(f):
    if f.next is None:
        return f.data
    return max(f.data,get_max(f.next))
def count_node(f):
    if f is None:
        return 0
    if f.next is None:
        return 1
    return(1+count_node(f.next))
def get_sum(f):
    if f is None:
        return 0
    # 当前节点的值 + 后面所有节点的值
    return f.data + get_sum(f.next)
def get_avg(f):
    if f is None: 
        return 0
    return get_sum(f) / count_node(f)