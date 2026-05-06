# from itertools import *
# pic = 'аб ак бв бк вг вк гд гк де дк ек'.split()
# tab = '25 256 45 357 123467 257 456'.split()
# for var in permutations('абвгдек'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

# from itertools import *
# def f(x, y, z, w):
#     return ((x <= z) and (z <= w)) or (y == (x or z))
# for a1,a2,a3,a4,a5,a6,a7 in product([0, 1], repeat=7):
#     table = [(a1, 1, a2, a3), (a4,a5,1,1), (a6,1,a7,1)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p,r))) for r in table] == [0,0,0]:
#                 print(*p)

# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x%3) + s
#         x //= 3
#     return s
# ans = []
# for n in range(1, 10000):
#     b = cc(n)
#     if n % 5 == 0:
#         b += '02'
#     else:
#         b += cc(n%5*3)[-2:]
#     r = int(b, 3)
#     if r == 192:
#         ans.append(n)
# print(min(ans))

# from itertools import *
# k = 0
# ans = []
# for x in product(sorted('ПАРУС'), repeat=5):
#     s = ''.join(x)
#     k += 1
#     if s.count('У') <= 1 and 'АА' not in s:
#         ans.append(k)
# print(max(ans)) 

# k = 0
# ans = []
# for s in open('files/09-20.txt'):
#     a = [int(x) for x in s.split()]
#     a1 = [x for x in a if x % 2 != 0]
#     a5 = [x for x in a if x > 50]
#     a0 = [x for x in a if x < 50]
#     k += 1
#     if sum(a1) % 7 == 0 or len(a0) > len(a5):
#         ans.append(k)
# print(len(ans))

# from ipaddress import *
# net = ip_network('191.128.66.83/255.192.0.0', 0)
# print(net[-2])

# max_count = 0
# best_x = 0

# for x in range(2, 2026):
#     t = 5**2025 + 5**200 - x
#     k = 0
#     while t > 0:
#         if t % 5 == 4:
#             k += 1
#         t //= 5
    
#     if k > max_count:
#         max_count = k
#         best_x = x
#     elif k == max_count:
#         # если количество одинаковое, выбираем большее x
#         best_x = max(best_x, x)

# print(f"Максимальное количество четверок: {max_count}")
# print(f"Максимальное x с таким количеством: {best_x}")


# from itertools import *
# def f(x):
#     P = 5<=x<=17
#     Q = 13<=x<=23
#     A = a1<=x<=a2
#     return (A <= P) or Q

# ox = [i/4 for i in range(4*4, 24*4)]
# m = []
# for a1, a2 in combinations(ox, 2):
#     if all(f(x)==1 for x in ox):
#         m.append(a2-a1)
# print(max(m))

# from sys import *
# setrecursionlimit(10**6)
# def f(n):
#     if n == 1:
#         return 1
#     if n > 1:
#         return n*f(n-1)
# print((f(2024) - f(2023))/f(2022))

# a = [int(x) for x in open('files/17---.txt')]
# am = max([x for x in a if x % 1000 == 321])
# ans = []

# for i in range(len(a)-2):
#     if ((10000<=a[i]<=99999) + (10000<=a[i-1]<=99999) + (10000<=a[i-2]<=99999) == 2) and (a[i]%5==0 or a[i-1]%5==0 or a[i-2]%5==0) and ((a[i]+a[i-1]+a[i-2] > am)):
#         ans.append(a[i]+a[i-1]+a[i-2])
# print(len(ans), max(ans))

# def f(c,e):
#     if c < e: return 0
#     if c == e: return 1
#     if c > e: return f(c-3,e)+f(c-5,e)+f(c//3,e)
# print(f(68,35)*f(35,14)*f(14,4))

# import math
# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)

# k = 0
# ans = []
# for n in range(316312, 451235):
#     d = div(n)
#     if len(d)>0:
#         d = math.prod(d)
#         if d % 14 == 0:
#             k += 1
#             ans.append(d)
# print(k, sum(map(int, str(max(ans)))))


from turtle import *
tracer(0)
screensize(5000,5000)
r = 10
for i in range(2):
    fd(21*r)
    rt(90)
    fd(27*r)
    rt(90)
up()
fd(9*r)
rt(90)
fd(10*r)
lt(90)
down()
for i in range(2):
    fd(86*r)
    rt(90)
    fd(47*r)
    rt(90)
up()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x*r,y*r)
        dot(3,'red')
mainloop()
update()
