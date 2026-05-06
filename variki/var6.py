# from itertools import *
# pic = 'ab ad bf bc cd de ef'.split()
# tab = '24 136 24 135 46 25'.split()
# for var in permutations('abcdef'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

# from itertools import *
# def f(x, y, z, w):
#     return (x and y and (not z)) or ((not w) and y and z)
# for a1,a2,a3,a4,a5 in product([0,1], repeat = 5):
#     table = [(0, a1, 1, 0), (a2, 1, 1, a3), (1, 1, a4, 1), (0, 1, a4, 1)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p,r))) for r in table] == [1, 1, 1, 1]:
#                 print(*p)

# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if n % 4 == 0:
#         b += b[:2]
#     else:
#         b += bin(n%4+1)[2:]
#     r = int(b, 2)
#     if r >= 50:
#         ans.append(n)
# print(min(ans))

# from itertools import *
# k = 0
# ans = []
# for x in product(sorted('КОТИА'), repeat = 5):
#     s = ''.join(x)
#     k += 1
#     if k % 2 != 0 and s[0] not in 'КТ' and s.count('О') == 2:
#         ans.append(k)
# print(max(ans))

# k = 0
# ans = []
# for s in open('files/09-19.txt'):
#     a = [int(x) for x in s.split()]
#     k += 1
#     a2 = [x for x in a if a.count(x) == 2]
#     a1 = [x for x in a if a.count(x) == 1]
#     if  k == 4972 and len(a2) == 2 and len(a1) == 4 and sum(a1) % a2[0] == 0:
#         print(a)
#         print(sum(a))
# # ans.append(k)
# # print(max(ans))

# from ipaddress import *
# net = ip_network('172.45.129.10/255.240.0.0', 0)
# print(net[-2])

# for x in range(5000, 1, -1):
#     t = 7*13**180 + 5*13**120 - x
#     c = 0
#     while t > 0:
#         if t % 13 == 0:
#             c += 1
#         t //= 13
#     if c == 60:
#         print(x)
#         break

# from sys import *
# setrecursionlimit(10**6)
# def f(n):
#     return 3*(g(n-4)+5)
# def g(n):
#     if n < 8:
#         return 3*n
#     if n >= 8:
#         return g(n-3)+2
# print(f(12345))

# def f(c, e):
#     if c > e or c == 8: return 0
#     if c == e: return 1
#     if c < e: return f(c+1, e) + f(c+3, e) + f(c*2, e)
# print(f(2, 5)*f(5, 13))

# from fnmatch import *
# for x in range(0, 10**10, 2026):
#     if fnmatch(str(x), '21*93?3*5?2'):
#         print(x, x//2026)

# a = [int(x) for x in open('files/17-001.txt')]
# a3 = max([x for x in a if x > 99 and x < 1000])
# ans = []

# for i in range(len(a) - 1):
#     if ((a[i] > 99 and a[i] < 1000) or (a[i-1] > 99 and a[i-1] < 1000)) and a[i]*a[i-1] % a3 == 0:
#         ans.append(a[i]*a[i-1])
# print(len(ans), min(ans))

# def f(c, m):
#     if c <= 25: return m%2==0
#     if m == 0: return 0
#     h = [f(c-4,m-1), f(c-6, m-1), f(c//3, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)',[c for c in range(26, 100) if not f(c, 1) and f(c, 2)])
# print('20)',[c for c in range(26, 100) if not f(c, 1) and f(c, 3)])
# print('21)',[c for c in range(26, 100) if not f(c, 2) and f(c, 4)])

# from turtle import *
# tracer(0)
# screensize(5000, 5000)
# r = 15
# for i in range(2):
#     fd(20*r)
#     lt(270)
#     bk(15*r)
#     rt(90)
# up()
# fd(10*r)
# rt(90)
# bk(20*r)
# lt(90)
# down()
# for i in range(2):
#     fd(6*r)
#     rt(90)
#     fd(6*r)
#     rt(90)
# up()
# for x in range(-50, 50):
#     for y in range(-50, 50):
#         goto(x*r,y*r)
#         dot(3, 'red')
# update()
# mainloop()

# from math import *
# for kod in range(1, 10000):
#     bit = ceil(log2(kod))
#     byte = ceil((bit*12)/8)
#     if byte*200000 >= 4*2**20:
#         print(kod)
#         break

# from itertools import *
# def f(x):
#     P = 15<=x<=70
#     Q = 40<=x<=100
#     A = a1<=x<=a2
#     return P <= ((A or ((not A) and Q)))

# ox = [i/4 for i in range(10*4, 105*4)]
# m = []
# for a1, a2 in combinations(ox, 2):
#     if all(f(x)==1 for x in ox):
#         m.append(a2-a1)
# print(min(m))

