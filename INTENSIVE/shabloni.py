#5)
# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x%3) + s
#         x //= 3
#     return s

# ans = []
# for n in range(1, 1000):
#     b = cc(n)
#     if n % 5 != 0:
#         b = b[:-1] + b[0] + cc(n%5)
#     else:
#         b = b + b[-1] + b[-1]
#     r = int(b, 3)
#     if r > 123:
#         ans.append(r)
# print(min(ans))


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
        