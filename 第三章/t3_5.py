# t3.5 假设以 I 和 O 分别表示入栈和出栈操作。栈的初态和终态均为空，入栈和出栈的操作序列可表示
# 为仅由 I 和 O 组成的序列，称可以操作的序列为合法序列，否则称为非法序列。

# ① 下面所示的序列中哪些是合法的？
# A. IOIIOIOO  B. IOOIOIIO  C. IIIOIOIO  D. IIIOOIOO

# ② 通过对 ① 的分析，写出一个算法，判定所给的操作序列是否合法。
# 若合法，返回 True，否则返回 False（假定被判定的操作序列已存入一维数组）。
def is_valid_sequence(ops):
    count=0
    for op in ops:
        if op == "I":
            count+=1
        else:
            count-=1
        if count <0:
            return False
    return True