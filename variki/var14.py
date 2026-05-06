# from itertools import *
# pic = 'ad ah ae bd bh bc cd cf eg fg gh'.split()
# tab = '346 348 12 127 678 15 458 257'.split()
# for var in permutations('abcdefgh'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

# from itertools import *
# def f(x, y,z, w):
#     return z or (x == (y <= w))
# for a1,a2,a3,a4 in product([0, 1], repeat = 4):
#     table = [(1, 0, 1, a1), (1, 0, a2, 1), (a3, a4, 1, 0)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [0, 0,0]:
#                 print(*p)

# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x%3) + s
#         x //= 3
#     return s
# ans = []
# for n in range(1, 1000):
#     b = cc(n)
#     if n % 5 == 0:
#         b += b[-2:]
#     else:
#         t = (n%5)*7
#         b += cc(t)
#     r = int(b, 3)
#     if r <= 273:
#         ans.append(n)
# print(max(ans))

# from itertools import *
# k = 0
# ans = []
# for x in product(sorted('БУРАТИНО'), repeat = 5):
#     s = ''.join(x)
#     am = [x for x in s if s.count(x)==1]
#     k += 1
#     if k % 2 != 0 and s[0] not in 'УАИО' and len(am) == 5:
#         ans.append(k)
# print(max(ans))

# k = 0
# for s in open('files/09-27.txt'):
#     a = sorted([int(x) for x in s.split()])
#     a1 = [x for x in a if a.count(x) == 1]
#     if len(a1) == 5 and (a[0] + a[-1] <= a[1]+a[2]+a[3]):
#         k += 1
# print(k)

# from fnmatch import *
# for x in range(0, 10**10, 2026):
#     if fnmatch(str(x), '431*7?14'):
#         print(x, x//2026)

