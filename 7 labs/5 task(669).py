def combine(seq1, seq2):
    res = []
    for x, y in zip(seq1, seq2):
        res.append(x)
        res.append(y)
    return res

s1 = input().split()
s2 = input().split()
print(*combine(s1, s2))