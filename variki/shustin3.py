#1)
# from itertools import *
# pic = 'ab af ad bc bg cd ce df ef eg'.split()
# tab = '457 567 45 136 123 247 126'.split()
# for var in permutations('abcdefg'):
#     if all(str(var.index(y) + 1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

#2)
# from  itertools import *
# def f(x, y, z, w):
#     return not((not(z <= y)) or (x == w) or x)
# for a1, a2, a3, a4, a5, a6, a7 in product([0, 1], repeat = 7):
#     table = [(0, 0, a1, a2), (a3, a4, 1, a5), (a6, 1, 0, a7)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1]:
#                 print(*p)

#5)
# ans = []
# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x % 7) + s
#         x //= 7
#     return s
# for n in range(1, 1000):
#     b = cc(n)
#     if sum(map(int, b)) % 2 == 0:
#          b += '555'
#     else:
#         b = '22' + b + '6'
#     r = int(b, 7)
#     if r < 12717:
#         ans.append(n)
# print(max(ans))

#8)
# from itertools import *
# k = 0
# for x in permutations('0123456789abc', 7):
#     s = ''.join(x)
#     s = s.replace('3', '1').replace('5', '1').replace('7', '1').replace('9', '1')
#     if s[0] != '0' and '1b' not in s and 'b1' not in s:
#         k += 1
# print(k)

#9)
# k = 0
# ans = []
# for s in open('files/09-10.txt'):
#     a = [int(x) for x in s.split()]
#     k += 1
#     if k == 5909:
#         print(sum(a))
#11)
# ans = []
# for n in range(4, 1000):
#     s = '>' + 25*'0' + n*'1' + 25*'2'
#     while '>1' in s or '>2' in s or '>0' in s:
#         if '>1' in s:
#             s = s.replace('>1', '22>')
#         if '>2' in s:
#             s = s.replace('>2', '2>')
#         if '>0' in s:
#             s = s.replace('>0', '1>')
#     s = s.replace('>', '0')
#     if sum(map(int, s)) > 999 and sum(map(int, s)) < 10000 and sum(map(int, s)) % 15 == 0:
#         ans.append(n)
# print(min(ans))

#14)
# x = 15*343**2031 + 7*49**1142 - 3*7**111 + 7**222 - 16809
# a = []
# while x > 0:
#     a = [x % 7] + a
#     x //= 7
#     a1 = [j for j in a if j % 2 != 0]
#     a2 = [j for j in a if j % 2 == 0]
# print(len(a2) - len(a1))

#6)
# from turtle import *
# tracer(0)
# r = 20
# screensize(5000, 5000)
# for i in range(4):
#     fd(50*r)
#     lt(90)
# up()
# fd(50*r)
# lt(135)
# down()
# for i in range(2):
#     fd(102*r)
#     lt(120)
#     fd(182*r)
#     lt(60)
# up()
# for x in range(-50, 50):
#     for y in range(-50, 50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# update()
# mainloop()