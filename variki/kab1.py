#5)
# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if n % 8 == 0:
#         b += b[-2:]
#     if n % 8 != 0:
#         b += bin(n%8*2)[2:]
#     r = int(b, 2)
#     if r > 3000:
#         ans.append(n)
# print(min(ans))

#8)
# from itertools import *
# k = 0
# ans = []
# for x in product(sorted('ГИРЛЯНДА'), repeat = 6):
#     s = ''.join(x)
#     k += 1
#     if k % 2 == 0 and s[0] != 'Я' and s.count('Д') == 3:
#         ans.append(k)
# print(max(ans))


#13)
# from ipaddress import *
# k = 0
# net = ip_network('192.168.248.176/255.255.255.240', 0)
# for ip in net:
#     t = bin(int(ip))[2:].zfill(32)
#     if t.count('0') == t.count('1'):
#         k += 1
# print(k)

#14)
# x = 361*2349**84 - 89**192 + 1953**481 * 4843**151
# k = 0
# while x > 0:
#     if x % 9 == 5:
#         k += 1
#     x //= 9
# print(k)


#16)
# from functools import *
# @lru_cache(None)
# def f(n):
#     if n <= 3: return n - 1
#     if n > 3 and n % 2 == 0: return f(n-2) + n//2 - f(n-4)
#     if n > 3 and n % 2 != 0: return f(n-1)*n + f(n-2)
# for i in range(1, 5000): f(i)
# print(f(4952) + 2*f(4958) + f(4964))


#24)
# from re import *
# s = open('files/24ny.txt').readline()
# rg = r'(HPY|NYN)+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m)//3)
# print(m)


#19-21)
# def f(s1, s2, m):
#     if s1 * s2 >= 70 : return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s1+1,s2,  m-1), f(s1*2,s2,  m-1), f(s1, s2+1, m-1), f(s1, s2*2, m-1)]
#     return any(h) if (m-1) % 2 == 0 else all(h)
#print('19)', [s for s in range(1, 65) if not f(5, s, 1) and f(5, s, 2)])#all -> any
# print('20)', [s for s in range(1, 65) if not f(5, s, 1) and f(5, s, 3)])
# print('21)', [s for s in range(1, 65) if not f(5, s, 2) and f(5, s, 4)])

#23)
# from functools import *

# @lru_cache(None)
# def f(c, e):
#     if c < e: return 0
#     if c == e: return 1
#     if c > e: return f(c-1, e) + f(c//2, e)

# for i in range(600, 0, -1):
#     f(i, 5)  
#     f(i, 0)  

# print(f(500, 5) * f(5, 0))


#25)
# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5) + 1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# k = 0
# for n in range(138310, 137983, -1):
#     if k == 5: break
#     d = div(n)
#     if len(d) == 2:
#         print(n, d[-1])
#         k += 1


#9)
# k = 0
# for s in open('files/09-32.txt'):
#     a = [int(x) for x in s.split()]
#     a1 = [x for x in a if a.count(x) == 1]
#     a3 = [x for x in a if a.count(x) == 3]
#     if len(a3) == 3 and len(a1) == 1 and a3[0] % 2 != 0 and a1[0] % 2 == 0:
#         k += 1
# print(k)

#11)
# from math import *
# bit = ceil(log2(138))
# byte = ceil(73*bit/8)
# a = (byte * 29696) // 2**10
# print(a)

#2)
# from itertools import *
# def f(p, y, h, n):
#     return y and not(y or h) or not(y <= h) and (n <= p)
# for a1, a2, a3, a4, a5, a6 in product([0, 1], repeat = 6):
#     table = [(a1, a2, a3, 1), (a4, 1, a5, 1), (a6, 1, 1, 1)]
#     if len(table) == len(set(table)):
#         for p in permutations('pyhn'):
#             if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1]:
#                 print(*p)


#1)
# from itertools import *
# pic = 'аб ав бв бд вг ге гд дж еж ез жз'.split()
# tab = '356 358 128 67 127 147 456 23'.split()
# for var in permutations('абвгдежз'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)


#6)
# from turtle import *
# tracer(0)
# screensize(3000, 3000)
# r = 80
# for i in range(12):
#     fd(4*r)
#     rt(144)
#     fd(4*r)
#     lt(72)
# up()
# for x in range(-50 ,50):
#     for y in range(-50, 50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# update()
# mainloop()


#17)
# ans = []
# a = [int(x) for x in open('files/17.txt')]
# am = min([x for x in a if x > 0 and x % 117 == 0])
# for i in range(len(a) - 1):
#     if ((a[i] < 0) + (a[i+1] < 0) == 1) and ((a[i] + a[i+1]) % am == 0):
#         ans.append(a[i]**2 + a[i+1]**2)
# print(len(ans), min(ans))


#27)
clA = [[], []]
for s in open('files/27_A.txt'):
    x, y = [float(d) for d in s.split()]
    if x > 40:
        clA[0].append([x, y])
    if x < 40:
        clA[1].append([x, y])
clB = [[], [], []]
for s in open('files/27_B.txt'):
    x, y = [float(d) for d in s.split()]
    if x > 200:
        clB[0].append([x, y])
    if x < 200 and x > -200:
        clB[1].append([x, y])
    if x < -200:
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
pxa = (c1a[0] + c2a[0]) // 2
pya = (c1a[1] + c2a[1]) // 2
print(int(abs(pxa)), int(abs(pya)))
c1b = centr(clB[0])
c2b = centr(clB[1])
c3b = centr(clB[2])
pxb = (c1b[0] + c2b[0] + c3b[0]) / 3
pyb = (c1b[1] + c2b[1] + c3b[1]) / 3
print(int(abs(pxb)), int(abs(pyb)))

