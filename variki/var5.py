#1)
# from itertools import *
# pic = 'ab bf bd af cg ce de dg ef'.split()
# tab = '256 134 267 27 16 135 34'.split()
# for var in permutations('abcdefg'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

#2)
# from itertools import *
# def f(x,y, z, w):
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
#     b += str(sum(map(int, b)) % 2)
#     b += str(sum(map(int, b)) % 2)
#     r = int(b, 2)
#     if r > 75:
#         ans.append(r)
# print(min(ans))


#8)
# from itertools import *
# k = 0
# for x in product('0123456789abcde', repeat = 5):
#     s = ''.join(x)
#     s = s.replace('b', 'a').replace('c','a').replace('d', 'a').replace('e', 'a')
#     if s[0] != '0' and s.count('8') == 1 and s.count('a') >= 2:
#         k += 1
# print(k)

#9)
# k = 0
# for s in open('files/09-18.txt'):
#     a = sorted([int(x) for x in s.split()])
#     if a[0] + a[-1] <= a[1] + a[2]:
#         k += 1
# print(k)

#14)
# for x in range(1, 2031):
#     a = 6**260 + 6**160 + 6**60 - x
#     t = 0
#     while a > 0:
#         if a % 6 == 0:
#             t += 1
#         a //= 6
#     if t == 202:
#         print(x)

#16)
# from sys import *
# setrecursionlimit(10**6)
# def f(n):
#     if n == 1: return 1
#     if n > 1: return (n+1) * f(n-1)
# print((f(2024) - 3*f(2023))/f(2022))

#19-21)
# def f(s, m):
#     if s >= 39: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s+1 ,m-1), f(s+3, m-1), f(s*2, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(1, 39) if not f(s, 1) and f(s, 2)])
# print('19)', [s for s in range(1, 39) if not f(s, 1) and f(s, 3)])
# print('19)', [s for s in range(1, 39) if not f(s, 2) and f(s, 4)])

#25)
# def div(x):
#     a = set()
#     for d in range(10, int(x**0.5)+1):
#         if x % d == 0:
#             # Проверяем оба делителя на окончание цифрой 9
#             if d % 10 == 9:
#                 a.add(d)
#             if (x // d) % 10 == 9:
#                 a.add(x // d)
#     return sorted(a) if a else []

# k = 0
# for i in range(800_001, 1_000_000):
#     a = div(i)
#     if len(a) > 0:
#         print(i, a[0])
#         k += 1
#     if k == 5:
#         break
