def index_bf(s, t, pos):
    """从主串 s 的索引 pos 开始查找 t"""
    if not 0 <= pos <= t.length:
        return -1
    i = pos
    j = 0
    while i < s.length and j < t.length:
        if s.ch[i] == t.ch[j]:
            i += 1
            j += 1
        else:
            i = i - j + 1
            j = 0
    # 如果找到了，则j==t.length跳出循环，反之i<s.length跳出循环
    if j == t.length:
        return i - j
    else:
        return -1
