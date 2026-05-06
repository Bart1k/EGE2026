#2)
# from itertools import *

# def f(x, y, z, w):
#     return not(((not x) or y) and (not w)) or not(z and not(y and w))

# for a1, a2, a3, a4, a5, a6, a7 in product([0, 1], repeat = 7):
#     table = [(0, a1, a2, 1), (a3, 1, a4, a5), (1, 0, a6, a7)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [0, 0, 0]:
#                 print(*p)

#1)
# from itertools import *

# tab = '234 157 147 138 268 58 23 456'.split()
# pic = 'af ag bd be bc ch de dg eh fg fh'.split()

# for var in permutations('abcdefgh'):
#     if all(str(var.index(y) + 1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if sum(map(int, b)) % 2 == 0:
#         b = '10' + b[2:] + '0'
#     else:
#         b = '11' + b[2:] + '1'
#     r = int(b, 2)
#     if r > 480:
#         ans.append(n)
# print(min(ans))

from itertools import *

# def f(x, y, z, w):
#     return x and (z <= w) and (not y)

# for a1, a2, a3, a4, a5, a6, a7 in product([0, 1], repeat = 7):
#     table = [(a1, a2, 1, a3) , (a4, 1, 0, a5) , (1, 0 , a6, a7)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1]:
#                 print(*p)

# from itertools import *

# tab = '457 567 45 136 123 247 126'.split()
# pic = 'af ad ab bc bg cd ce df ef eg'.split()

# for var in permutations('abcdefg'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)


# from itertools import *

# def f(x, y, z, w):
#     return not( y <= x) or (z <= w) or (not z)

# for a1,a2,a3,a4,a5,a6,a7 in product([0, 1] , repeat = 7):
#     table = [(a1, 0, a2, a3), (0, 1, a4, a5), (1, a6 , a7, 0)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [0, 0, 0]:
#                 print(*p)

# ans = []
# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x % 3) + s
#         x //= 3
#     return s

# for n in range(1, 1000):
#     b = cc(n)
#     if n % 3 == 0:
#         b = '1' + b + '02'
#     else:
#         b += cc(n%3*4)
#     r = int(b, 3)
#     if r < 199:
#         ans.append(n)
# print(max(ans))


# from turtle import *

# tracer(0)
# r = 20
# screensize(5000, 5000)

# for i in range(5):
#     fd(40*r)
#     rt(90)
#     fd(46*r)
#     rt(90)
# up()
# fd(19*r)
# rt(90)
# fd(19*r)
# lt(90)
# down()
# for i in range(5):
#     fd(37*r)
#     rt(90)
#     fd(19*r)
#     rt(90)
# up()
# for x in range(-50, 50):
#     for y in range(-50, 50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# update()
# mainloop()


# from itertools import *

# tab = '245 136 25 15 134 2'.split()
# pic = 'аб ад бв бг вд ве де'.split()

# for var in permutations('абвгде'):
#     if all(str(var.index(y) + 1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

# from itertools import *

# tab = '23 168 158 578 347 27 456 234'.split()
# pic = 'ae af bd bh bg cf cg de df eh gh'.split()

# for var in permutations('abcdefgh'):
#     if all(str(var.index(y) + 1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

# def f(x, y, z, w):
#     return not(x <= y) or (z == w) or z

# for a1, a2, a3, a4, a5, a6, a7 in product([0, 1], repeat = 7):
#     table = [(0, 0, a1, a2), (a3, a4, 1, a5), (a6, 1, 0, a7)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [0, 0, 0]:
#                 print(*p)

# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x % 3) + s
#         x //= 3
#     return s

# ans = []
# for n in range(1, 1000):
#     b = cc(n)
#     if n % 3 == 0:
#         b += b[-2:]
#     else:
#         b += cc(n%3*5)
#     r = int(b, 3)
#     if r >= 290:
#         ans.append(n)
# print(min(ans))

from turtle import *
tracer(0)
r = 20
screensize(5000, 5000)

for i in range(9):
    fd(20*r)
    rt(90)
    fd(6*r)
    rt(90)
up()
fd(1*r)
rt(90)
fd(5*r)
lt(90)
down()
for i in range(90):
    fd(50*r)
    rt(90)
    fd(70*r)
    rt(90)
up()
for x in range(-50, 50):
    for y in range(-50 , 50):
        goto(x*r, y*r)
        dot(3, 'red')
update()
mainloop()