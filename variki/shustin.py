#1)
# from itertools import *
# tab = '45 4567 56 12 123 237 26'.split()
# pic = 'аб аж бж бг вд ве ге дж еж'.split()
# for var in permutations('абвгдеж'):
#     if all(str(var.index(y) + 1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

#2)
# from itertools import *
# def f(x, y, z, w):
#     return ((z <= x) and (x <= y)) or (w == (z or x))
# for a1,a2,a3,a4,a5,a6,a7 in product([0, 1], repeat = 7):
#     table = [(a1, 1, a2, a3), (a4, a5, 1, 1), (a6, 1, a7, 1)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [0 ,0, 0]:
#                 print(*p)

#5)
# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if sum(map(int, b)) % 2 == 0:
#         b = '11' + b[2:] + '1'
#     else:
#         if b.count('0') < b.count('1'):
#             b += '0'
#         else:
#             b += '1'
#     r = int(b, 2)
#     if r > 271:
#         ans.append(n)
# print(min(ans))

#19-21)
# def f(s, m):
#     if s >= 471: return m%2==0
#     if m == 0: return 0
#     h = [f(s+4, m-1), f(s+7, m - 1), f(s*4, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)

# print('19)', [s for s in range(1, 471) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(1, 471) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(1, 471) if not f(s, 2) and f(s, 4)])

#8)
# from itertools import *
# ans = []
# k = 0
# for x in product(sorted('ЦИФЕРБЛАТ'), repeat = 5):
#     s = ''.join(x)
#     k += 1
#     if k % 2 != 0 and s[0] not in 'ИЕА' and s.count('Ц') == s.count('Ф'):
#         ans.append(k)
# print(len(ans))
#9)
# k = 0
# for s in open('files/09-11.txt'):
#     a = sorted([int(x) for x in s.split()])
#     a1 = [x for x in a if a.count(x) == 1]
#     if len(a1) == 7 and a[0]*a[1] <= a[2]+a[3]+a[4]+a[5]+a[6]:
#         k += 1
# print(k)

#12)
# s = 234*'3'
# while '33333' in s or '1111' in s:
#     if '33333' in s:
#         s = s.replace('33333', '111', 1)
#     else:
#         s = s.replace('111', '33', 1)
# print(s)
# print(3**5)

#14)
# alph = '0123456789abcd'
# for x in alph:
#     n1 = int(f'4b3{x}1c7', 14)
#     n2 = int(f'5{x}g83f7', 17)
#     n = n1+n2
#     if n % 15 == 0:
#         print(n // 15)
#         break


#16)
# import sys
# sys.setrecursionlimit(10**6)
# def f(n):
#     if n < 1000: return 66
#     else: return f(n-5) + 100
# print(f(180000) - f(100000))

#6)
from turtle import *
tracer(0)
r = 15
screensize(2000, 2000)
left(90)
rt(30)
for i in range(18):
    fd(11*r)
    rt(120)
    fd(11*r)
    rt(60)
up()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x*r, y*r)
        dot(3, 'red')
update()
mainloop()

#11)
