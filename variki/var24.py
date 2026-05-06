#5)
# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x % 7) + s
#         x //= 7
#     return s
# ans = []
# for n in range(1, 1000):
#     b = cc(n)
#     b = str((n%5)) + b + str((n%3))
#     r = int(b, 7)
#     if r >= 100 and r <= 999:
#         ans.append(r)
# print(max(ans))

#6)
# from turtle import *
# tracer(0)
# r = 15
# screensize(5000, 5000)
# for _ in range(10):
#     for _ in range(3):
#         fd(3*r)
#         rt(90)
#         fd(3*r)
#         rt(270)
#     rt(90)
# up()
# for x in range(-50, 50):
#     for y in range(-50 ,50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# mainloop()
# update()


#7)
#print((3*2**23)/(1920*1080))


#9)
# k = 0
# for s in open('files/09-30.txt'):
#     a = [int(x) for x in s.split()]
#     a2 = [x for x in a if a.count(x) == 2]
#     a1 = [x for x in a if a.count(x) == 1]
#     am2 = [a[i] for i in range(0, 7, 2)]
#     am1 = [a[i] for i in range(1, 7, 2)]
#     if len(a2) == 2 and len(a1) == 5 and max(am1) < max(am2):
#         k += 1
# print(k)

#16)
# from sys import *
# setrecursionlimit(10**6)
# def f(n):
#     if n <= 2:
#         return 1
#     if n > 2:
#         return (5*n+8) * f(n-2)
# print(f(6532)/f(6530))

#24)
# s = open('files/24__7h7cq.txt').readline()
# ka = kb = l = m = 0
# for r in range(len(s)):
#     if s[r] == 'A': ka += 1
#     if s[r] == 'B': kb += 1
#     while ka > 1 or kb > 1:
#         if s[l] == 'A': ka -= 1
#         if s[l] == 'B': kb -= 1
#         l += 1
#     if ka == 1 and kb == 1:
#         m = max(m, r - l + 1)
# print(m)


#25)
# from fnmatch import *
# ans = []
# for x in range(10**4, 10**7):
#     s = str(x)
#     cht = [int(i) for i in s if int(i) % 2 == 0]
#     ncht = [int(i) for i in s if int(i) % 2 != 0]
#     if fnmatch(str(x), '3*4?50') and len(cht) > len(ncht):
#         ans.append(x)
# print(len(ans))


#19-21)
# def f(s1, s2, m):
#     if s1 + s2 >= 78: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s1+3,s2,  m-1), f(s1*2,s2,  m-1), f(s1, s2+3, m-1), f(s1, s2*2, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# #print('19)', [s for s in range(1, 71) if not f(7, s, 1) and f(7, s, 2)])#all->any
# print('20)', [s for s in range(1, 71) if not f(7, s, 1) and f(7, s, 3)])
# print('21)', [s for s in range(1, 71) if not f(7, s, 2) and f(7, s, 4)])

#14)
# from ipaddress import *
# k = 0
# net = ip_network('42.54.160.28/255.255.255.252', 0)
# for ip in net:
#     t = bin(int(ip)).zfill(32)
#     if '1111' not in t:
#         k += 1
# print(k)

# for x in range(2, 46):
#     a1 = 1*47**4 + x*47**3 + 2*47**2 + 4*47**1 + 11
#     a2 = x*47**4 + 2*47**3 + 2*47 + 4
#     a3 = 6*47**3 + x*47**2 + 8
#     t = a1+a2-a3
#     if t % 46 == 0:
#         print(x, t)
#         break


#27)
# clA = [[], [], [], []]
# for s in open('files/5_A__5vo3z.txt'):
#     values = [float(d) for d in s.split()]
#     if len(values) >= 2:  # Only process lines with at least 2 values
#         x, y = values[0], values[1]  # Take only first two values
#         if x < 3 and x > 3 and y > 0 and y < 3:
#             clA[0].append((x, y))
#         if x > 3 and x < 6 and y < -4:
#             clA[1].append((x, y))
#         if y > 3 and y < 6 and x < -1:
#             clA[2].append((x, y))
#         if x < -5 and y < -7:
#             clA[3].append((x, y))

# clB = [[], [], [], [], [], [], []]
# for s in open('files/5_B__5vo42.txt'):
#     values = [float(d) for d in s.split()]
#     if len(values) >= 2:  # Only process lines with at least 2 values
#         x, y = values[0], values[1]  # Take only first two values
#         if x > 4 and x < 5.5 and y > 2 and y < 4:
#             clB[0].append((x, y))
#         if y > 7 and x > -1 and x < 1:
#             clB[1].append((x, y))
#         if x < 0 and x > -1.5 and y < 0 and y > -1.5:
#             clB[2].append((x, y))
#         if x > 5 and x < 6.5 and y < -3.5 and y > -5.5:
#             clB[3].append((x, y))
#         if y < -4.5 and y > -6 and x < 2.5 and x > 0:
#             clB[4].append((x, y))
#         if y > 4.75 and y < 6 and x < 3 and x > 1.5:
#             clB[5].append((x, y))
#         if y > -4.25 and x > 2 and x < 3.5 and y < -3:
#             clB[6].append((x, y))

# from math import *

# def dist(p1, p2):
#     return sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)

# def center(cl):
#     if not cl:  # Handle empty clusters
#         return (0, 0)
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]

# cenA = [center(cl) for cl in clA if cl]  # Only non-empty clusters
# pxa = abs(sum(x for x, y in cenA)) / len(cenA) if cenA else 0
# pya = abs(sum(y for x, y in cenA)) / len(cenA) if cenA else 0

# cenB = [center(cl) for cl in clB if cl]  # Only non-empty clusters
# pxb = abs(sum(x for x, y in cenB)) / len(cenB) if cenB else 0
# pyb = abs(sum(y for x, y in cenB)) / len(cenB) if cenB else 0

# print(int(abs(pxa) * 100), int(abs(pya) * 100))
# print(int(abs(pxb) * 100), int(abs(pyb) * 100))


from itertools import *
pic = 'АЕ АД АГ БЗ БД БГ БВ ВЗ ВЕ ГД ДЖ'.split()
tab = '36 68 1568 67 378 1234 458 2357'.split()
for var in permutations('АБВГДЕЖЗ'):
    if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
        print(*var)