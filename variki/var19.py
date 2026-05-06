# # 25)
# import math
# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# k = 0
# for n in range(405001, 10**9):
#     if k == 5: break
#     d = div(n)
#     if len(d) > 0:
#         p = (d[0]*d[-1])//2
#     else:
#         p = int(math.isqrt(n))
#     if p % 3 == 0:
#         print(n, p)
#         k += 1

#24)
# s = open('files/24.txt').readline()
# m = 2
# for c in '02468': s = s.replace(c, '0')
# for l in range(len(s)):
#     for r in range(m, len(s)):
#         c = s[l:r]
#         if '00' not in c and ['13', '31', '15', '51', '17', '71', '19', '91', '35', '53', '37', '73', '39', '93', '57', '75', '59', '95', '79', '97'] not in c:
#             print(c)


# from sys import *
# setrecursionlimit(10**6)
# def g(n):
#     return f(n-3)
# def f(n):
#     if n <= 20:
#         return 177
#     if n > 20:
#         return g(n-2) + 4
# print(g(22222))
    

# for p in range(15, 36):
#     if int('DAD', p) + int('ABED', p) == int('BAD', p) + 206698:
#         print(p)

# p = list(range(10, 1001))
# q = list(range(27, 2223))
# a = list(range(1, 3000))
# for x in range(1, 3000):
#     if ((x not in a) or (((x in p) == (x in q)) <= (x not in a))) == False:
#         a.remove(x)
# print(a)
# print(a[-1] - a[0])


# from ipaddress import *
# net = ip_network('241.184.128.0/255.255.240.0', 0)
# k = 0
# for ip in net:
#     t = bin(int(ip))[2:].zfill(32)
#     if t[-1] != t[-2]:
#         k += 1
# print(k)

# from itertools import *
# k = 0
# for x in product('0123456', repeat= 7):
#     s = ''.join(x)
#     if s[0] != '0':
#         for c in '0246': s = s.replace(c, '0')
#         for c in '135': s = s.replace(c, '1')
#         if s.count('01') == 2:
#             k += 1
# print(k)

