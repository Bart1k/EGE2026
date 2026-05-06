# #5)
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
#     if n % 3 != 0:
#         b += cc(n%3*5)
#     r = int(b, 3)
#     if r > 150:
#         ans.append(r)
# print(min(ans))

# #8)
# from itertools import *
# ans = []
# k = 0
# for x in product(sorted('ТЕОРИЯ'), repeat = 6):
#     s = ''.join(x)
#     k += 1
#     if k % 2 != 0 and s[0] not in 'РТЯ' and s.count('И') >= 2:
#         ans.append(k)
# print(max(ans))


# #13)
# from ipaddress import *
# net = ip_network('205.99.68.249/255.255.248.0', 0)
# print(net[-2])


#14)
# x = 2*2401**525 + 3*343**524 - 4*49**523 + 5*49**522 - 6*7**521 - 35
# k = 0
# while x > 0:
#     if x % 49 <= 9: 
#         k += 1
#     x //= 49
# print(k)


# #16)
# from functools import *
# def f(n):
#     return g(n-1) + g(n-3)
# @lru_cache(None)
# def g(n):
#     if n <= 9: return 3*n
#     if n > 9: return g(n-4) + 2
# for i in range(1, 43000): g(i)
# print(f(42999))


# #11)
# from math import *
# for l in range(1, 1000):
#     bit = ceil(log2(27))
#     byte = ceil(l*bit/8)
#     if byte*7564230 >= 31*2**20:
#         print(l)
#         break

# #19-21)
# def f(s, m):
#     if s <= 16: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s-3, m-1), f(s-8, m-1), f(s//3, m-1)]
#     return any(h) if (m-1) % 2 == 0 else all(h)
# print('19)', [s for s in range(17, 100) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(17, 100) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(17, 100) if not f(s, 2) and f(s, 4)])


# def f(c, e):
#     if c < e or c == 13: return 0
#     if c == e: return 1
#     if c > e: return f(c-1, e) + f(c-2, e) + f(c//3, e)
# print(f(19, 6) * f(6, 4))


#24)
# s = open('files/24 (3).txt').readline().strip()
# for c in '02468': s = s.replace(c, '0')
# k1 = k2 = l = m = 0

# for r in range(len(s)):
#     if s[r] == 'S': k1 += 1
#     if s[r] == '0': k2 += 1
#     while k1 > 35 or k2 > 1 or (k1 == 35 and k2 == 1 and s[l] != '0'):
#         if s[l] == 'S': k1 -= 1
#         if s[l] == '0': k2 -= 1
#         l += 1
    
#     if k1 == 35 and k2 == 1: 
#         m = max(m, r - l + 1)

# print(m)

# #25)
# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5) + 1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# k = 0
# for n in range(500001, 501001):
#     if k == 5: break
#     d = div(n)
#     if len(d) > 0:
#         r = sum(d)
#         if r % 10 == 6:
#             print(n, r)
#             k += 1


# k = 0
# ans = []
# for s in open('files/09-31.txt'):
#     a = sorted([int(x) for x in s.split()])
#     k += 1
#     a1 = [x for x in a if a.count(x) == 1]
#     if ((a[0] + a[-1]) * 2) == ((a[1] + a[2] + a[3]) * 3):
#         ans.append(k)
# print(max(ans))




# from turtle import *
# tracer(0)
# screensize(3000, 3000)
# r = 15
# for i in range(2):
#     fd(3*r)
#     rt(90)
#     fd(20*r)
#     rt(90)
# up()
# bk(8*r)
# rt(90)
# fd(9*r)
# lt(90)
# down()
# for i in range(2):
#     fd(16*r)
#     rt(90)
#     fd(8*r)
#     rt(90)
# up()
# for x in range(-50, 50):
#     for y in range(-50, 50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# mainloop()
# update()


# from itertools import *
# def f(x, y,z ,w):
#     return (x <= y) and z and (not w)
# for a1, a2, a3, a4, a5, a6 in product([0, 1], repeat = 6):
#     table = [(0, 1, a1, a2), (1, 1, a3, a4), (1, a5, 1 ,a6)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1]:
#                 print(*p)


# from itertools import *
# pic = 'ag af be bc bd cd cf eg fg'.split()
# tab = '24 134 267 125 47 37 356'.split()
# for var in permutations('abcdefg'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)


# a = [int(x) for x in open('files/17.txt')]
# am = min([x for x in a if 100<=x<=999 and x % 10 == 7])
# ans = []
# for i in range(len(a) - 1):
#     if ((100<=a[i]<=999) + (100<=a[i+1]<=999) == 1) and ((a[i] + a[i+1]) % am == 0):
#         ans.append(a[i] + a[i+1])
# print(len(ans), min(ans))


# clA = [[], []]
# for s in open('files/27_A.txt'):
#     x, y = [float(d) for d in s.replace(',', '.').split()]
#     if y > 15:
#         clA[0].append([x, y])
#     if y < 15:
#         clA[1].append([x, y])
# clB = [[], [], []]
# for s in open('files/27_B.txt'):
#     x, y = [float(d) for d in s.replace(',', '.').split()]
#     if x > 20 and y < 36:
#         clB[0].append([x, y])
#     if x > 12 and x < 20:
#         clB[1].append([x, y])
#     if x < 12 and x > 3:
#         clB[2].append([x, y])
# from math import *
# def centr(cl):
#     m = []
#     for p in cl:
#         s = sum(dist(p, p1) for p1 in cl)
#         m.append([s, p])
#     return min(m)[1]
# c1a = centr(clA[0])
# c2a = centr(clA[1])
# p1 = c1a[0] + c2a[0]
# p2 = c1a[1] + c2a[1]
# print(int(abs(p1*10000)), int(abs(p2*10000)))
# c1b = centr(clB[0])
# c2b = centr(clB[1])
# c3b = centr(clB[2])
# ras = [dist(c1b, c2b), dist(c1b, c3b), dist(c2b ,c3b)]
# q1 = min(ras)
# q2 = max(ras)
# print(int(abs(q1*10000)), int(abs(q2*10000)))
