# def f(c, e):
#     if c > e or c == 40: return 0
#     if c == e: return 1
#     if c < e: return f(c+2, e) + f(c+3, e) + f(c*2, e)
# print(f(17, 35)* f(35, 73))

# s = open('files/24_24453.txt').readline()
# m = 2
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r]
#         if c.count('73W') > 52 or c.count('D') > 30: break
#         if c.count('73W') >= 26 and c.count('73W') <= 52 and c.count('D') <= 30:
#             m = max(m, len(c))
# print(m)

#from fnmatch import *
# for x in range(0, 10**10, 7244):
#     if fnmatch(str(x), '12*937?4'):
#         print(x, x//7244)


# def f(s, m):
#     if s >= 73: return m % 2 == 0
#     if m == 0: return 0
#     if s % 2 == 0: 
#         h = [f(s+4, m-1), f(s*3, m-1)]
#     if s % 2 != 0:
#         h = [f(s+4, m-1), f(s*2, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(1, 53) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(1, 53) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(1, 53) if not f(s, 2) and f(s, 4)])

# def f(x, y):
#     return (a+x>11) or (x - y < a) and (11*x - 4*y > 4)
# for a in range(1, 1000):
#     if all(f(x, y) == 1 for x in range(1, 1000) for y in range(1, 1000)):
#         print(a)
#         break

# x = 11*1237**2021 - 228**2022 - 21*743**2024 + 43**2025 - 5*7**2026 - 5313
# k = 0 
# while x > 0:
#     if x % 33 > 12:
#         k += 1
#     x //= 33
# print(k)

# from ipaddress import *
# for mask in range(33):
#     net = ip_network(f'136.128.196.48/{mask}', 0)
#     print(net, net.netmask)

# def f(n):
#     if n < 2:
#         return 1
#     if n >= 2 and n % 2 == 0:
#         return 3*f(n-1) - 2*n
#     if n >= 2 and n % 2 != 0:
#         return f(n-1) + n
# print(f(145))

# from math import *
# bit = ceil(log2(33))
# byte = ceil(17*bit/8)
# print((byte*1095)/2**10)


# from itertools import *
# k = 0
# for x in product(sorted('ГОРА'), repeat = 6):
#     s = ''.join(x)
#     k += 1
#     if k == 2045:
#         print(s)

# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x%9) + s
#         x //= 9
#     return s
# ans = []
# for n in range(1, 1000):
#     b = cc(n)
#     t = sum(map(int, b))
#     b += str((t%5))
#     r = int(b, 9)
#     if r >= 583:
#         ans.append(r)
# print(min(ans))


# from itertools import *
# def f(x, y, z, w):
#     return (y <= z) and not((y or w) <= (z and x))
# for a1, a2, a3, a4 , a5 in product([0, 1], repeat = 5):
#     table = [(1, 1, a1, 1), (a2, 1, 1, a3), (1, 1, a4, a5)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1]:
#                 print(*p)

# from itertools import *
# pic = 'АБ АВ АЕ БВ ВЕ ВГ ГД ДЖ ДЕ ЕЖ'.split()
# tab = '24567 17 67 156 14 1347 1236'.split()
# for var in permutations('АБВГДЕЖ'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)


# from turtle import *
# tracer(0)
# r = 10
# screensize(3000, 3000)
# for i in range(2):
#     fd(9*r)
#     rt(90)
#     fd(15*r)
#     rt(90)
# up()
# fd(12*r)
# rt(90)
# down()
# for i in range(2):
#     fd(6*r)
#     rt(90)
#     fd(12*r)
#     rt(90)
# up()
# for x in range(-50, 50):
#     for y in range(-50, 50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# mainloop()
# update()

# t = (4148*2568*27*123)/2**13
# print(t)

# ans = []
# k = 0
# for s in open('files/09-28.txt'):
#     a = [int(x) for x in s.split()]
#     k += 1
#     a2 = [x for x in a if a.count(x) == 2]
#     a4 = [x for x in a if a.count(x) == 4]
#     if len(a2) == 2 and len(a4) == 4 and a2[0]%8 > a4[0]%8:
#         ans.append(k)
# print(max(ans) + min(ans))


a = [int(x) for x in open('files/17_24434.txt')]
am = max([j for j in a if j % 11 == 0])
ans = []
for i in range(len(a) - 2):
    if (((100<=a[i]<=999) + (100<=a[i+1]<=999) + (100<=a[i+2]<=999)) >= 1) and ((a[i]+a[i+1]+a[i+2]) >= am):
        ans.append(a[i]+a[i+1]+a[i+2])
print(len(ans), max(ans))