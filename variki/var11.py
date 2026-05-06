# def f(n):
#     d = []
#     i = 2
#     while i**2 <= n:
#         if n % i == 0:
#             d.append(i)
#             n //= i
#         else:
#             i += 1
#     d.append(n)
#     return d
# k = 0
# for n in range(1324728, 10**9):
#     if k == 5: break
#     d = f(n)
#     if len(d) == 2:
#         if str(d[0]).count('5') == 1 and str(d[1]).count('5') == 1:
#             print(n, max(d))
#             k += 1


# def f(c, e):
#     if c < e or c == 13: return 0
#     if c == e: return 1
#     if c > e: return f(c-1, e)+f(c-2, e)+f(c//3, e)
# print(f(19,6)*f(6,4))

# def f(s ,m):
#     if s <= 11: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s-3, m-1), f(s-7, m-1), f(s//3, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(12, 100) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(12, 100) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(12, 100) if not f(s, 2) and f(s, 4)])

# from itertools import *
# pic = 'ah ag bc bf bh cg de dg ef fh'.split()
# tab = '478 38 256 15 34 37 168 127'.split()
# for var in permutations('abcdefgh'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

# from itertools import *
# def f(x, y, z, w):
#     return (x <= y) and z and (not w)
# for a1,a2,a3,a4,a5,a6 in product([0, 1], repeat = 6):
#     table = [(0, 1, a1, a2), (1, 1, a3, a4), (1, a5, 1, a6)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1]:
#                 print(*p)

# for x in range(1, 3001):
#     t = 9**150 + 9**30 - x
#     k = 0
#     while t > 0:
#         if t % 9 == 0:
#             k += 1
#         t //= 9
#     if k == 122:
#         print(x)
#         break

# def f(x, y):
#     return (x*y>a) or (x>y) or (11>x)
# for a in range(1000, 0, -1):
#     if all(f(x, y) == 1 for x in range(0, 1000) for y in range(0, 1000)):
#         print(a)
#         break

# from sys import *
# setrecursionlimit(10**6)
# def f(n):
#     if n < 10:
#         return n
#     if n >= 10:
#         return 3*n + f(n-3)
# print((f(6250)+2*f(6244))//f(6238))

# a = [int(x) for x in open('files/17).txt')]
# am = min([x for x in a if 100<=x<=999 and x % 10 == 7])
# ans = []
# for i in range(len(a) - 1):
#     if ((100<=a[i]<=999) + (100<=a[i+1]<=999) == 1) and ((a[i]+a[i+1])%am == 0):
#         ans.append(a[i]+a[i+1])
# print(len(ans), min(ans))

# from ipaddress import *
# net = ip_network('45.172.106.203/255.255.252.0', 0)
# print(net[-2])

# from math import *
# for kod in range(1, 200):
#     bit  = ceil(log2(kod))
#     byte = ceil(172*bit/8)
#     if byte*356984 >= 54*2**20:
#         print(kod)
#         break

# k = 0
# ans = []
# for s in open('files/09-25.txt'):
#     a = [int(x) for x in s.split()]
#     k += 1
#     a3 = [x for x in a if a.count(x) == 3]
#     a1 = [x for x in a if a.count(x) == 1]
#     if len(a1) == 3 and len(a3) == 3 and (sum(a1)/len(a1) < a3[0]):
#         ans.append(k)
# print(max(ans))

# from itertools import *
# k = 0
# ans = []
# for x in product(sorted('ТЕОРИЯ'), repeat = 6):
#     s = ''.join(x)
#     k += 1
#     if k % 2 != 0 and s[0] not in 'РТЯ' and s.count('И')>=2:
#         ans.append(k)
# print(max(ans))

# a = (1920*1080*23*120)/2**13
# b = (1280*1024*21*120)/2**13
# print(a-b)

# from turtle import *
# tracer(0)
# screensize(3000, 3000)
# r = 15
# for i in range(2):
#     fd(3*r)
#     rt(90)
#     fd(20*r)
#     rt(90)
# up()
# bk(7*r)
# rt(90)
# fd(9*r)
# lt(90)
# down()
# for i in range(2):
#     fd(16*r)
#     rt(90)
#     fd(8*r)
#     rt(90)
# up()
# for x in range(-50, 50):
#     for y in range(-50, 50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# mainloop()
# update()
# print(153+84-36)

# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if n % 3 == 0:
#         b += b[-3:]
#     else:
#         b += bin(n%3*3)[2:]
#     r = int(b, 2)
#     if r < 130:
#         ans.append(n)
# print(max(ans))


