def get_lps(t):
    n = len(t)
    lps = [0] * n
    i = 1
    j = 0
    while i < n:
        if t[i] == t[j]:  # 匹配成功
            j += 1
            lps[i] = j
            i += 1
        elif t[i] != t[j] and j != 0:  # 匹配失败，找影子
            j = lps[j - 1]
        else:  # 没影子了
            lps[i] = 0
            i += 1
    return lps
def get_next(t):
    lps = get_lps(t)
    next = [0]*len(t)
    for i in range(len(t)-1,0,-1):
        next[i]=lps[i-1]
    next[0]=-1
    return next

def index_kmp(s, t, pos):
    arr = get_next(t)
    i = pos
    j = 0
    while i < len(s) and j < len(t):
        if s[i] == t[j]:
            i += 1
            j += 1
        elif j != 0:
            j = arr[j]
        else:
            i += 1
    if j == len(t):
        return i - j
    else:
        return -1


s = "ababcababa"
t = "ababa"
print(index_kmp(s, t, 0))

t1 = "ababaabab"
t2 = "ababaaababaa"
t3 = "ababa"

print(get_next(t2))
