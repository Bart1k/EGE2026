#1)
# from itertools import *
# pic = 'ад аж аи аг аб бе би вг ве гж'.split()
# tab = '23 14 1456 2357 36 34578 46 6'.split()
# for var in permutations('абвгдежи'):
#     if all(str(var.index(y) + 1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

#2)
# from itertools import *
# def f(x, y, z, w):
#     return y or (x and w) or (w == z)
# for a1, a2, a3, a4, a5 in product([0, 1], repeat = 5):
#     table = [(a1, 0, 0, a2), (1, 1, 0 , a3), (1, a4, a5, 0)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [0, 0, 0]:
#                 print(*p)

#5)
# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x%3) + s
#         x //= 3
#     return s
# ans = []
# for n in range(1, 1000):
#     b = cc(n)
#     if b.count('2') >= 1:
#         b += '0'
#     if b.count('2') == 0:
#         b += cc(n%10//2)
#     r = int(b, 3)
#     if r >= 202:
#         ans.append(r)
# print(min(ans))

#9)
# k = 0
# for s in open('files/09-17.txt'):
#     a = [int(x) for x in s.split()]
#     a2 = [x for x in a if a.count(x) == 2]
#     a1 = [x for x in a if a.count(x) == 1]
#     ch = [x for x in a if x % 2 == 0]
#     nch = [x for x in a if x % 2 != 0]
#     if len(a2) == 2 and len(a1) == 4 and sum(nch) < sum(ch):
#         k += 1
# print(k)

#14)
# from string import *
# for x in printable[:17]:
#     a = int(f'370{x}102', 17) + int(f'8{x}3719', 17)
#     if a % 11 == 0:
#         print(x, a // 11)

#16)
# from functools import *
# @lru_cache(None)
# def f(n):
#     if n < 100:
#         return 5 + n + f(n+2)
#     if n >= 100:
#         return n + 2
# for i in range(1, 102): f(i)
# print(f(90) - f(101))

#19-21)
# def f(s, m):
#     if s >= 64: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s+1, m-1), f(s*2, m-1)]
#     return any(h) if (m-1)%2 == 0 else all(h)
# print('19)', [s for s in range(1, 64) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(1, 64) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(1, 64) if not f(s, 2) and f(s, 4)])

#8)
# from itertools import *
# k = 0
# for x in product('01234', repeat = 5):
#     s = ''.join(x)
#     if s[0] != '0' and s.count('3') == 0:
#         s = s.replace('2', '0').replace('4', '0').replace('3', '1')
#         if '00' not in s and '11' not in s:
#             k += 1
# print(k)

#6)
# from turtle import *
# tracer(0)
# screensize(500, 500)
# r = 10
# for i in range(7):
#     fd(10*r)
#     rt(120)
# up()
# for x in range(-50, 50):
#     for y in range(-50 ,50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# update()
# mainloop()