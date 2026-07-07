#1)
# from itertools import *
# tab = '258 17 56 68 138 347 26 145'.split()
# pic = 'ad ag ac bc bh cg dh ef eg fh'.split()
# for var in permutations('abcdefgh'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

#2)
# from itertools import *
# def f(x, y, z, w):
#     return (x or y) and (not(y==z)) and (not w)

# for a1, a2, a3, a4 in product([0, 1], repeat = 4):
#     table = [(1, a1, 1, a2), (0, 1, a3, 0), (a4, 1, 1, 0)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1]:
#                 print(*p)
#5)
# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if n % 3 == 0:
#         b += b[-3:]
#     else:
#         b += bin(n%3*3)[2:]
#     r = int(b, 2)
#     if r >= 200:
#         ans.append(n)
# print(min(ans))

#8)
# from itertools import *
# ans = []
# k = 0
# for x in product(sorted('СТРОКА'), repeat = 5):
#     s = ''.join(x)
#     k += 1
#     if k % 2 == 0 and s[0] not in 'АСТ' and s.count('О') == 2:
#         ans.append(k) 
# print(max(ans))

#9)
# for s in open('files/09-12.txt'):
#     k = 0
#     a = [int(x) for x in s.split()]
#     k += 1
#     a3 = [x for x in a if a.count(x) == 3]
#     a1 = [x for x in a if a.count(x) == 1]
#     if len(a3)== 3 and len(a1) == 4 and (a1[0] + a1[1] + a1[2] + a1[3]) / 4 <= a3[0]:
#         print(sum(a))

#6)
# from turtle import *
# tracer(0)
# r = 15
# screensize(5000, 5000)
# for i in range(2):
#     fd(14*r)
#     lt(270)
#     bk(12*r)
#     rt(90)
# up()
# fd(9*r)
# rt(90)
# bk(7*r)
# lt(90)
# down()
# for i in range(2):
#     fd(13*r)
#     rt(90)
#     fd(6*r)
#     rt(90)
# up()
# for x in range(-50, 50):
#     for y in range(-50, 50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# update()
# mainloop()

#19-21)
# def f(s, m):
#     if s <= 30: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s-3, m-1), f(s-5, m-1), f(s//4, m-1)]
#     return any(h) if (m-1)%2 == 0 else all(h)
# print('19)', [s for s in range(31, 1000) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(31, 1000) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(31, 1000) if not f(s, 2) and f(s, 4)])

#7)
# a = (1024*768*30*100)/2**13
# b = (800*600*28*100)/2**13
# print(a-b)
# print(35*7)

#14)
# x = 2*2187**2020 + 729**2021 - 2*243**2022 + 81**2023 - 2*27**2024 - 6561
# k = 0
# while x > 0:
#     if x % 27 > 9:
#         k += 1
#     x //= 27
# print(k)

# from string import *
# for x in printable[:29]:
#     a = int(f'923{x}874', 29) + int(f'524{x}6152', 29)
#     if a % 28 == 0:
#         print(x, a // 28)

# for x in range(3000, 0, -1):
#     a = 9*11**210 + 8*11**150 - x
#     k = 0
#     while a > 0:
#         if a % 11 == 0: k += 1
#         a //= 11
#     if k == 60:
#         print(x)
#         break

#16)
from sys import *
setrecursionlimit(10000)
def f(n):
    return 2*(g(n-3) + 8)
def g(n):
    if n < 10:
        return 2*n
    return g(n-2) + 1

print(f(15548))