f1 = {x for x in range(1, 250) if x % 3 == 0}

def f(c, e):
    if c == e: return 1
    if c in f1 or (c > 105 or c < 1): return 0
    return f(c-1, e) + f(c+3, e) + f(c*2, e)
   
print(f(5, 100))
# def f(n):
#     d = []
#     i  = 2
#     while i**2 <= n:
#         if n % i == 0:
#             d.append(i)
#             n //= i
#         else:
#             i += 1
#     d.append(n)
#     return d
# k = 0
# for n in range(13475124, 10**10):
#     if k == 5:break
#     d = f(n)
#     if len(d) == 5 and str(d[0]).count('5') == 1 and str(d[1]).count('5') == 1 and str(d[2]).count('5') == 1 and str(d[3]).count('5') == 1 and str(d[4]).count('5') == 1:
#         print(n, max(d))
#         k += 1


# def f(s1,s2, m):
#     if s1+s2 >= 154: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s1+1, s2, m-1), f(s1*3, s2, m-1), f(s1, s2+1, m-1), f(s1, s2*3, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# #print('19)', [s for s in range(1, 131) if not f(5, s, 1) and f(5, s, 2)])#all-->any
# print('20)', [s for s in range(1, 131) if not f(5, s, 1) and f(5, s, 3)])
# print('21)', [s for s in range(1, 131) if not f(5, s, 2) and f(5, s, 4)])

# import sys
# sys.setrecursionlimit(10**6)

# def g(n):
#     if n < 100:
#         return n
#     else:
#         return f(n - 3) + 1

# def f(n):
#     return g(n - 2)

# result = f(5000)
# print(result)


# def f(x, y):
#     return (x<a)or(x*y>50)or(x>y+10)
# for a in range(1, 1000):
#     if all(f(x, y) == 1 for x in range(1, 1000) for y in range(1, 1000)):
#         print(a)
#         break


# from string import *
# for x in printable[:32]:
#     t = int(f'54{x}45', 32) + int(f'96{x}', 32) * int(f'12{x}1',32)
#     if t % 8 == 0:
#         print(x ,t)
# a = 342051968
# b = bin(a)[2:].count('1')
# print(b)

# from ipaddress import *
# net = ip_network('202.54.79.201/255.255.254.0', 0)
# print(net[-2])

# from math import *
# for kod in range(1, 1000):
#     bit = ceil(log2(kod))
#     byte = ceil(270*bit/8)
#     if byte*100000>=32*2**20:
#         print(kod)
#         break

# s = open('files/24.txt').readline()
# m = 2
# for c in '0123456789': s= s.replace(c, '0')
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r]
#         if c[0] != '0' and c[-1] != '0'

# from itertools import *
# pic = 'af bc bg ch cd cf df dh de eg'.split()
# tab = '28 1678 7 58 46 25 238 1247'.split()
# for var in permutations('abcdefgh'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

# from itertools import *
# def f(x, y, z, w):
#     return x and (w == (z == (y and w)))
# for a1,a2,a3,a4,a5 in product([0, 1], repeat = 5):
#     table = [(1, 0, 1, a1), (0, a2, a3, 0), (1 ,0, a4, a5)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1]:
#                 print(*p)

# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x%3) + s
#         x //= 3
#     return s
# ans = []
# for n in range(1, 1000):
#     b = cc(n)
#     if sum(map(int, b)) % 9 == 0:
#         b += '2'
#     else:
#         b += cc((sum(map(int, b)))%9)
#     r = int(b, 3)
#     if n > 166:
#         ans.append(r)
# print(min(ans))


# a = (3024*4032*8*75)/100
# print(a*10800)
# b = (32*2**33)/a
# print(b)
# print(10800-3757-3757)


# a = [int(x) for x in open('files/17.txt')]
# ans = []
# am = [x for x in a if x < 0 and abs(x) % 3 == 0]
# for i in range(len(a) - 1):
#     if ((a[i]<0 and a[i+1]>0) or (a[i]>0 and a[i+1]<0)) and (abs((a[i])-(a[i+1])) % len(am) == 0):
#         ans.append(a[i]+a[i+1])
# print(len(ans), max(ans))

# from itertools import *
# k = 0
# for x in product('0123456789', repeat = 4):
#     s = ''.join(x)
#     if (s[0]+s[1]<='23' and s[2]+s[3]<='59') and (int(s[0]) + int(s[1]) == int(s[2])+int(s[3])) and (int(s[0])%2==0 and int(s[1])%2==0 and int(s[2])%2==0 and int(s[3])%2==0):
#         k += 1
# print(k)

# k = 0 
# ans = []
# for s in open('files/09-26.txt'):
#     a = sorted([int(x) for x in s.split()])
#     k += 1
#     a2 = [x for x in a if a.count(x) == 2]
#     a1 = [x for x in a if a.count(x) == 1]
#     if len(a2) == 4 and len(a1) == 2 and a[0]!=a[1] and a[-1]!=a[-2] and k == 4956:
#         print(a)
#         print(46+120+120)
# #         ans.append(k)
# # print(min(ans))

# from turtle import *
# screensize(1000, 1000)
# r = 15
# tracer(0)
# for i in range(24):
#     fd(10*r)
#     rt(90)
#     fd(5*r)
# up()
# lt(90)
# fd(7*r)
# rt(90)
# down()
# for i in range(22):
#     fd(8*r)
#     rt(90)
#     fd(20*r)
#     rt(90)
# up()
# for x in range(-50, 50):
#     for y in range(-50, 50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# update()
# mainloop()