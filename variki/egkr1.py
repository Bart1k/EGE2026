#1)
# from itertools import *
# pic = 'ag af ad bf bc be cg ce cd dg de fg'.split()
# tab = '467 356 2457 1357 234 127 1346'.split()
# for var in permutations('abcdefg'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

# from itertools import *
# def f(x, y, z, w):
#     return ((not w) <= x) <= ((y and z) and (x == (not w)))
# for a1,a2,a3,a4 in product([0, 1], repeat = 4):
#     table = [(0, 1, a1, 0), (1, a2, 1, 0), (a3, 0, 1, a4)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1]:
#                 print(*p)

# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x%3)+s
#         x //= 3
#     return s
# ans = []
# for n in range(1, 1000):
#     b = cc(n)
#     if n % 3 == 0:
#         b += '10'
#     else:
#         b += cc(n%3*5)
#     r = int(b, 3)
#     if r > 130:
#         ans.append(n)
# print(min(ans))


# from itertools import *
# k = 0
# ans = []
# for x in product(sorted('КОМПЬЮТЕР'), repeat = 5):
#     s = ''.join(x)
#     k += 1
#     if k % 2 != 0 and s[0] not in 'КО' and s.count('Т') >= 3:
#         ans.append(k)
# print(min(ans))

# k = 0
# ans = []
# for s in open('files/09-22.txt'):
#     a = [int(x) for x in s.split()]
#     k += 1
#     a4 = [x for x in a if a.count(x) == 4]
#     a1 = [x for x in a if a.count(x) == 1]
#     avg = sum(a) / len(a)
#     if len(a4) == 4 and len(a1) == 3 and avg >= a4[0] and k == 131:
#         print(a)
# #         ans.append(k)
# # print(min(ans))


# from ipaddress import *
# net = ip_network(f'172.96.132.47/255.240.0.0', 0)
# print(net[-2])

# ans = []
# for x in range(1, 3001):
#     t = 5*7**156 + 3*7**10 - x**31
#     k = 0
#     while t > 0:
#         if t % 7 == 0:
#             k += 1
#         t //= 7
#     if k == 15:
#         ans.append(x)
# print(len(ans))

# def f(x):
#     return ((x%a!=0) <= (x%21!=0)) or ((x%35!=0) <= (x%5==0))
# for a in range(10000, 1, -1):
#     if all(f(x) == 1 for x in range(1, 100000)):
#         print(a)

# from functools import *
# @lru_cache(None)
# def f(n):
#     if n <= 3:
#         return n + 3
#     return f(n-1) +2 * f(n-2) - f(n-3)
# print(f(100))

# def f(c, e):
#     if c < e or c == 8: return 0
#     if c == e: return 1
#     if c > e: return f(c-2, e) + f(c-5, e) + f(c//4, e)
# print(f(23,15)*f(15,3))

from fnmatch import *
for x in range(0, 10**7):
    if fnmatch(str(x), '2?45*380'):
        print(x , x//2026)

# def f(s, m):
#     if s <= 20: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s-4, m-1), f(s-6, m-1), f(s//3, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(21, 10000) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(21, 10000) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(21, 10000) if not f(s, 2) and f(s, 4)])

# a = [int(x) for x in open('files/17-220.txt')]
# am = min([x for x in a if 100<=abs(x)<=999])
# ans = []
# for i in range(len(a) - 1):
#     if (((100<=a[i]<=999) + (100<=a[i+1]<=999)) == 1) and ((a[i]+a[i+1])%am==0):
#         ans.append(a[i]+a[i+1])
# print(len(ans), max(ans))

# from turtle import *
# screensize(5000, 5000)
# r = 10
# tracer(0)
# for i in range(3):
#     fd(25*r)
#     lt(90)
#     fd(30*r)
#     lt(90)
# up()
# fd(20*r)
# rt(90)
# bk(7*r)
# lt(90)
# down()
# for i in range(3):
#     fd(60*r)
#     rt(90)
#     fd(30*r)
#     rt(90)
# up()
# for x in range(-50, 50):
#     for y in range(-50, 50):
#         goto(x*r ,y*r)
#         dot(3, 'red')
# update()
# mainloop()

# from math import *
# for kod in range(1, 1000):
#     bit = ceil( log2(kod) )
#     byte = ceil(3425*bit/8)
#     if byte * 2718281 >= 9*2**30:
#         print(kod)
#         break
