#1)
# from itertools import *
# pic = 'аб ав аг бг вг ге гд гз гж дж ез жз'.split()
# tab = '235 13 1245678 36 13 347 368 37'.split()
# for var in permutations('абвгдежз'):
#     if all(str(var.index(y) + 1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

#2)
# from itertools import *
# def f(x, y, z, w):
#     return (w <= y) <= (z <= x) or (not z)
# for a1,a2, a3, a4 in product([0, 1], repeat = 4):
#     table = [(a1, 1, a2, 1), (1, 1, a3, 0), (0, a4, 1, 1)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [0, 1, 0]:
#                 print(table, *p)


#5)
# ans = []
# for n in range(2, 1000):
#     b = bin(n)[2:]
#     if len(b) % 2 == 0:
#         b = b[:len(b)//2] + '010' + b[len(b)//2:]
#     else:
#         b += b[-1]
#         b = b[:len(b)//2] + '101' + b[len(b)//2:]
#     r = int(b, 2)
#     if r > 414:
#         ans.append(r)
# print(min(ans))

#14)
# ans1 = []
# ans = []
# for x in range(1, 10001):
#     mn = 10000003043240234234239048203482934829034820934823840239439248023
#     t = oct(8**200 + 2**100 -2*x)[2:]
#     if sum(map(int, t)) < mn:
#         mn = sum(map(int, t))
#         ans1.append(mn)
#         mal = min(ans1)
#         if mal == mn:
#             ans.append(x)
# print(mal ,max(ans))


#12)
# ans = []
# for n in range(4, 1000):
#     s = '2' + n*'5'
#     while '25' in s or '355' in s or '555' in s:
#         if '25' in s: s = s.replace('25', '5', 1)
#         if '355' in s: s = s.replace('355', '522', 1)
#         if '555' in s: s = s.replace('555', '3', 1)
#     if s.count('2') == 10:
#         t = sum(map(int, s))
#         ans.append(t)
# print(max(ans))
    

#8)
# from itertools import *
# k = 0
# for x in permutations('0123456789abcdef', 5):
#     s = ''.join(x)
#     s = s.replace('e', 'd').replace('f', 'd')
#     if s[0] != '0' and s.count('7') >= 1 and s.count('dd') == 2:
#         k += 1
# print(k)

#9)
ans = []
k = 0
for s in open('files/09-9.txt'):
    a = [int(x) for x in s.split()]
    a1 = [x for x in a if a.count(x) > 1]
    if len(a1) > 1 and a[0] % 3 == 0 and a[1] % 3 == 0 and a[2] % 3 == 0 and a[3] % 3 == 0: 
        k += 1
    ans.append(k)
print(sum(ans))

#11)
# from math import log2, ceil
# ans = []
# for kod in range(2, 1000):
#     char = ceil( log2(kod) )
#     num = ceil(100*char/8)
#     if num*400000 >= 30*2**20 and num*400000 <= 43*2**20:
#         ans.append(kod)
# print(len(ans))

# from turtle import *
# tracer(0)
# r = 20
# screensize(5000, 5000)
# for i in range(2):
#     fd(31*r)
#     rt(90)
#     fd(16*r)
#     rt(90)
# for i in range(2):
#     fd(7*r)
#     rt(90)
#     fd(40*r)
#     rt(90)
# up()
# fd(13*r)
# rt(90)
# fd(6*r)
# lt(90)
# down()
# for i in range(2):
#     fd(100*r)
#     rt(90)
#     fd(50*r)
#     rt(90)
# up()
# for x in range(-50, 50):
#     for y in range(-50, 50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# update()
# mainloop()