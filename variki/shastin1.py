#1)
# from itertools import *

# tab = '26 147 456 237 37 13 245'.split()
# pic = 'ac ae bd bg cf cg de ef fg'.split()
# for var in permutations('abcdefg'):
#     if all(str(var.index(y) + 1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

#2)
# from itertools import *
# def f(x, y, z, w):
#     return not(((not x) or w) and (not y)) or not(z and not(w and y))

# for a1,a2,a3,a4,a5,a6,a7 in product([0, 1], repeat = 7):
#     table = [(0, a1, a2, 1), (a3, 1, a4, a5), (1, 0, a6, a7)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [0, 0, 0]:
#                 print(*p)

#9)
# ans = []
# k = 0
# for s in open('files/09-7.txt'):
#     a = [int(x) for x in s.split()]
#     k += 1
#     a3 = [x for x in a if a.count(x) == 3]
#     a1 = [x for x in a if a.count(x) == 1]
#     if len(a3) == 6 and len(a1) == 2 and (a1[0] + a1[1])**3 > a[0]*6**2:
#         ans.append(k)
# print(min(ans))

#8)
# from itertools import *
# k = 0
# ans = []
# for x in product(sorted('ЖИВОДЕРНЯ'), repeat = 5):
#     s = ''.join(x)
#     k += 1
#     if k % 2 == 0 and s[0] == s[-1] and s.count('Р') > 2:
#         ans.append(k)
# print(max(ans))

#5)
# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x % 3) + s
#         x //= 3
#     return s

# ans = []
# for n in range(1, 1000):
#     b = cc(n)
#     if n % 5 == 0: 
#         b += b[-2:]
#     else:
#         b += cc(n%5*2)
#     r = int(b, 3)
#     if r <= 514:
#         ans.append(r)
# print(max(ans))

#6)
# from turtle import *
# tracer(0)
# m = 20
# screensize(5000, 5000)
# for i in range(3):
#     fd(10*m)
#     rt(90)
#     fd(15*m)
#     rt(90)
# up()
# fd(4*m)
# rt(90)
# fd(7*m)
# lt(90)
# down()
# for i in range(2):
#     fd(80*m)
#     rt(90)
#     fd(60*m)
#     rt(90)
# up()
# for x in range(-60 , 60):
#     for y in range(-60, 60):
#         goto(x*m, y*m)
#         dot(3, 'red')
# update()
# mainloop()