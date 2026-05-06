#1)
# from itertools import *
# tab = '23567 145 146 23 127 137 156'.split()
# pic = 'ab ad ae bd bc cd cf de df eg fg'.split()
# for var in permutations('abcdefg'):
#     if all(str(var.index(y) + 1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

#2)
# from itertools import *
# def f(x, y, z ,w):
#     return (x == (not y)) <= ((x and w) == z)
# for a1, a2, a3, a4, a5 in product([0, 1], repeat = 5):
#     table = [(1, 1, a1, a2), (1, 1, a3, 1), (a4, 1, 1, a5)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [0, 0, 0]:
#                 print(*p)

#5)
# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if n % 2 == 0:
#         b += '01'
#     else:
#         b += '11'
#     r = int(b, 2)
#     if r > 279:
#         ans.append(n)
# print(min(ans))

#6)
# from turtle import *
# tracer(0)
# r = 15
# screensize(5000, 5000)
# for i in range(4):
#     fd(12*r)
#     lt(270)
# up()
# for i in range(3):
#     fd(1*r)
#     lt(270)
#     fd(1*r)
#     lt(90)
# down()
# for i in range(2):
#     fd(8*r)
#     lt(270)
#     fd(12*r)
#     lt(270)
# up()
# for x in range(-50, 50):
#     for y in range(-50, 50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# update()
# mainloop()

#8)
# from itertools import *
# k = 0
# for x in product('ЦИФРА', repeat = 5):
#     s = ''.join(x)
#     if s[0] not in 'ИА':
#         k += 1
# print(k)

#9)
# k = 0
# for s in open('files/09-15.txt'):
#     a = [int(x) for x in s.split()]
#     a2 = [x for x in a if a.count(x) == 2]
#     a1 = [x for x in a if a.count(x) == 1]
#     if (len(a2) == 4 and len(a1) == 3) and (sum(a2)/4 > sum(a1)/3):
#         k += 1
# print(k)

#16)
# def f(n):
#     if n <= 1:
#         return n
#     if n > 1 and n % 3 == 0:
#         return f(n/3)
#     if n > 1 and n % 3 != 0:
#         return n + f(n+2)
# print(f(17))

#14)
# x = 6**120 + 216**3 - 55
# a = []
# while x > 0:
#     a = [x % 6] + a
#     x //= 6
# print(a.count(5))

#19-21)
# def f(s, m):
#     if s >= 83: return m%2==0
#     if m==0: return 0
#     h = [f(s+2, m-1), f(s+3, m-1), f(s*4, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(6, 81) if f(s, 1)])
# print('20)', [s for s in range(6, 81) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(6, 81) if not f(s, 2) and f(s, 4)])

#12)
s = 10*'5' + 30*'7' + 50*'2'
while '5' in s or '77' in s or '222' in s:
    if '5' in s:
        s = s.replace('5', '77', 1)
    elif '77' in s:
        s = s.replace('77', '7', 1)
    elif '222' in s:
        s = s.replace('222', '5', 1)
print(s)