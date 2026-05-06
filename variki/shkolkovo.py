#1)
from itertools import *
tab = '246 34678 267 128 78 123 235 245'.split()
pic = 'ab ag bh bc ch cd dh de eh ef fh fg gh'.split()
for var in permutations('abcdefgh'):
    if all(str(var.index(y) + 1) in tab[var.index(x)] for x, y in pic):
        print(*var)

#2)
# from itertools import *
# def f(x, y, z, w):
#     return ((x == z) or w) <= (y and w or x)
# for a1, a2, a3, a4, a5, a6, a7, a8 in product([0, 1], repeat = 8):
#     table = [(a1, a2, 1, a3), (a4, a5, 1, 1), (1, a6, a7, a8)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [0, 0, 0]:
#                 print(*p)

#5)
# ans = []
# for n in range(1, 1000):
#     b = oct(n)[2:]
#     if n % 4 == 0:
#         b = '1' + b
#     else:
#         b += '1'
#     r = int(b, 8)
#     if r > 590 and r < 650:
#         ans.append(r)
# print(len(ans))


#8)
# from itertools import *
# k = 0
# for x in permutations('ВЕРСИЯ', 6):
#     s = ''.join(x)
#     s = s.replace('Р', 'В').replace('С', 'В')
#     if 'ВВ' not in s and s[1] != 'Я' and s[3] != 'Я':
#         k += 1
# print(k)

#9)
# k = 0
# for s in open('files/09-8.txt'):
#     a = [int(x) for x in s.split()]
#     if a[1] > a[3] and a[2] - a[0] == a[4] - a[2] > 0:
#         k += 1
# print(k)

# s = 120*'0' + 230*'7' + 160*'1'
# while '07' in s or '711' in s or '777' in s:
#     if '07' in s:
#         s = s.replace('07', '71', 1)
#     elif '711' in s:
#         s = s.replace('711', '07', 1)
#     else:
#         s = s.replace('777', '7', 1)
# print(s)

#6)
# from turtle import *
# tracer(0)
# m = 20
# screensize(5000, 5000)
# rt(90)
# for i in range(5):
#     fd(10*m)
#     rt(144)
# up()
# for x in range(-50, 50):
#     for y in range(-50, 50):
#         goto(x*m, y*m)
#         dot(3, 'red')
# update()
# mainloop()