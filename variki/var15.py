# from itertools import *
# pic = 'af bc bg ch cf cd df dh de eg'.split()
# tab = '28 1678 7 58 46 25 238 1247'.split()
# for var in permutations('abcdefgh'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

# from itertools import *
# def f(x, y, z, w):
#     return x and (w == (z == (y and w)))
# for a1,a2,a3,a4,a5 in product([0, 1], repeat = 5):
#     table = [(1, 0, 1,a1), (0, a2, a3, 0), (1, 0, a4, a5)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [1,1, 1]:
#                 print(*p)

def cc(x):
    s = ''
    while x > 0:
        s = str(x%3) + s
        x //= 3
    return s
ans = []
for n in range(1, 1000):
    b = cc(n)
    t = sum(map(int, b))
    if t % 9 == 0:
        b += '2'
    else:
        b += cc(t % 9)
    r = int(b, 3)
    if n > 166:
        ans.append(r)
print(min(ans))