#1)
# from itertools import *
# pic = 'af ab bf bd ce cg de dg ef'.split()
# tab = '256 134 267 27 16 135 34'.split()
# for var in permutations('abcdefg'):
#     if all(str(var.index(y) + 1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

#2)
# from itertools import *
# def f(x, y, z, w):
#     return not(x <= z) or (y == w) or y
# for a1, a2, a3, a4, a5, a6, a7 in product([0, 1], repeat = 7):
#     table = [(1, 0, a1, a2), (a3, 1, 0, a4), (0, a5, a6, a7)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [0, 0, 0]:
#                 print(*p)

#5)
# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     b += str((sum(map(int, b)) % 2))
#     b += str((sum(map(int, b)) % 2))
#     r = int(b, 2)
#     if r > 75:
#         ans.append(r)
# print(min(ans))

#8)
# from itertools import *
# k = 0
# for x in product('0123456789abcde', repeat = 5):
#     s = ''.join(x)
#     s = s.replace('b', 'a').replace('c', 'a').replace('d', 'a').replace('e', 'a')
#     if s[0] != '0' and s.count('8') == 1 and s.count('a') >= 2:
#         k += 1
# print(k)

#9)
# k = 0
# for s in open('files/09-16.txt'):
#     a = sorted([int(x) for x in s.split()])
#     if a[0] + a[-1] <= a[1] + a[2]:
#         k += 1
# print(k)

#14)
# for x in range(1, 2031):
#     s = 6**260 + 6**160 + 6**60 - x
#     a = ''
#     while s > 0:
#         a = str(s%6) + a
#         s //= 6
#     if a.count('0') == 202:
#         print(x)
#         break

#16)
from sys import *
setrecursionlimit(10**6)
def f(n):
    if n == 1:
        return 1
    if n > 1:
        return (n + 1) * f(n - 1)
print((f(2024) - 3*f(2023)) / f(2022))

#19-21)
# def f(s, m):
#     if s >= 39: return m%2 == 0
#     if m == 0: return 0
#     h = [f(s+1, m-1), f(s+3, m-1), f(s*2, m-1)]
#     return any(h) if (m-1)%2 ==0 else all(h)
# print('19)', [s for s in range(1, 39) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(1, 39) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(1, 39) if not f(s, 2) and f(s, 4)])