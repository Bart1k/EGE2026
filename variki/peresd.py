# from itertools import *
# def f(x, y, z, w):
#     return ((x or y) <= z) or (y == w) or z

# for a1, a2, a3, a4 in product([0, 1], repeat = 4):
#     table = [(0, 1, a1, a2), (1, a3, 1, 0), (a4, 1, 1, 0)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [0 ,0 ,0]:
#                 print(*p)

ans = []
for n in range(1, 1000):
    b = bin(n)[2:]
    if n % 2 == 0:
        b = '10' + b
    else:
        b = '1' + b + '01'
    r = int(b, 2)
    if r < 30:
        ans.append(n)
print(max(ans))


# from itertools import *

# tab = '24 134 267 125 47 37 356'.split()
# pic = 'ag af be bc bd cf cd eg fg'.split()

# for var in permutations('abcdefg'):
#     if all(str(var.index(y) + 1) in tab[var.index(x)] for x, y in pic):
#         print(*var)