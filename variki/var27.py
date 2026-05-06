#5)
# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if n % 3 == 0:
#         b += b[-3:]
#     if n % 3 != 0:
#         b += bin(n%3*3)[2:]
#     r = int(b, 2)
#     if r < 130:
#         ans.append(n)
# print(max(ans))


#13)
# from ipaddress import *
# k = 0
# for mask in range(33):
#     net = ip_network(f'111.233.75.16/{mask}', 0)
#     print(net)

#15)
# def f(x, y):
#     return (x**2<=136) or (y < 4*x + a - 70) or (2*y>51)
# for a in range(1, 1000):
#     if all(f(x, y) == 1 for x in range(1, 1000) for y in range(1, 1000)):
#         print(a)
#         break


#14)
# k = 0
# x = 3*3125**8 + 2*625**7 - 4*625**6 + 3*125**5 - 2*25**4 - 2025
# while x > 0:
#     if x % 25 == 0:
#         k += 1
#     x //= 25
# print(k)


#16)
# from functools import *
# @lru_cache(None)
# def f(n): 
#     if n < 3: return 1
#     if n > 2 and n % 2 == 0: return f(n-1) + n - 1
#     if n > 2 and n % 2 != 0: return f(n-2) + 2*n - 2
# for i in range(1, 100): f(i)
# print(f(33))


#25)
# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5) + 1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# k = 0
# for n in range(500001, 600000):
#     if k == 5: break
#     d = div(n)
#     if len(d) > 0:
#         r = sum(d)
#         if r % 9 == 0:
#             print(n, r)
#             k += 1


#19)
# def f(s, m):
#     if s <+ 27: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s-3, m-1), f(s-6, m-1), f(s//3, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)',[s for s in range(28, 100) if not f(s, 1) and f(s, 2)])
# print('20)',[s for s in range(28, 100) if not f(s, 1) and f(s, 3)])
# print('21)',[s for s in range(28, 100) if not f(s, 2) and f(s, 4)])


#8)
# from itertools import *
# k = 0
# for x in set(permutations('СОРТИРОВКА')):
#     s = ''.join(x)
#     for g in 'ОИА': s = s.replace(g, 'А')
#     for i in 'СРТВК': s = s.replace(i, 'К')
#     if 'ААА' not in s and 'ККК' not in s:
#         k += 1
# print(k)


#23)
# def f(c, e, p1, p2):
#     if c == 30: p1 = 1
#     if c == 60: p2 = 1
#     if c >= e: return c == e and 0 < p1 + p2 < 2
#     if c < e: return f(c+1, e, p1, p2) + f(c*2, e, p1, p2) + f(c*3, e, p1, p2)
# print(f(10, 70, 0, 0))


#9)
# k = 0
# for s in open('files/09-33.txt'):
#     a = sorted([int(x) for x in s.split()])
#     if (a[0] + a[-1]) < (a[1] + a[2]):
#         k += 1
# print(k)

#11)
# from math import *
# for x in range(1000, 1, -1):
#     bit = ceil(log2(10+52+70))
#     byte = ceil(18*bit/8)
#     if (byte + x)*2000 <= 100*2**10:
#         print(x)
#         break


#17)
# a = [int(x) for x in open('files/17.txt')]
# am = max([x for x in a if 1000<=abs(x)<=9999 and x < 0 and abs(x)%9==0])
# ans = []
# for i in range(len(a) - 1):
#     if ((a[i] < 0) + (a[i+1]<0) == 1) and ((a[i] + a[i+1]) > am):
#         ans.append(a[i]**2 + a[i+1]**2)
# print(len(ans), min(ans))


#6)
# from turtle import *
# r = 30
# screensize(3000, 3000)
# tracer(0)
# for i in range(4):
#     fd(12*r)
#     lt(90)
# up()
# rt(270)
# bk(-7)
# lt(180)
# down()
# for i in range(4):
#     fd(8*r)
#     rt(270)
# up()
# for x in range(-50, 50):
#     for y in range(-50, 50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# update()
# mainloop()


#2)
# from itertools import *
# def f(x, y, z, w):
#     return not(not(z <= y) or (x == w) or x)
# for a1, a2, a3, a4, a5, a6, a7 in product([0, 1], repeat = 7):
#     table = [(0, 0, a1, a2), (a3, a4, 1, a5), (a6, 1, 0, a7)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p ,r))) for r in table] == [1, 1,  1]:
#                 print(*p)

#1)
# from itertools import *
# pic = 'аб аж бж бг вд ве ге еж дж'.split()
# tab = '45 4567 56 12 123 237 26'.split()
# for var in permutations('абвгдеж'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)


#27)
clA = [[], []]
for s in open('files/27_A.txt'):
    x, y = [float(d) for d in s.split()]
    if y > 10:
        clA[0].append([x, y])
    if y < 10:
        clA[1].append([x, y])
clB = [[], [], []]
for s in open('files/27_B.txt'):
    x, y = [float(d) for d in s.split()]
    if x > 20 and x < 30:
        clB[0].append([x, y])
    if y < 14 and x < 20 and y > 8:
        clB[1].append([x, y])
    if y > 14 and y < 22:
        clB[2].append([x, y])

from math import *
def centr(cl):
    m = []
    for p in cl:
        s = sum(dist(p, p1) for p1 in cl)
        m.append([s, p])
    return min(m)[1]
c1a = centr(clA[0])
c2a = centr(clA[1])
p1 = c1a[0] + c2a[0]
p2 = c2a[1] + c1a[1]
#print(abs(int(p1*10000)), abs(int(p2*10000)))
b1min = min([dist(x1,x2) for x1 in clB[0] for x2 in clB[1]])
b1max = max([dist(x1,x2) for x1 in clB[0] for x2 in clB[1]])
b2min = min([dist(x1,x2) for x1 in clB[0] for x2 in clB[2]])
b2max = max([dist(x1,x2) for x1 in clB[0] for x2 in clB[2]])
b3min = min([dist(x1,x2) for x1 in clB[1] for x2 in clB[2]])
b3max = max([dist(x1,x2) for x1 in clB[1] for x2 in clB[2]])
q1 = min(b1min, b2min, b3min)
q2 = max(b1max, b2max, b3max)
print(abs(int(q1*10000)), abs(int(q2*10000)))