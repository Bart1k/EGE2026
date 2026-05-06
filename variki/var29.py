# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if sum(map(int, b)) % 2 == 0:
#         b += '0'
#     else:
#         b += '1'
#     if sum(map(int, b)) % 2 == 0:
#         b += '0'
#     else:
#         b += '1'
#     r = int(b, 2)
#     if r > 75:
#         ans.append(r)
# print(min(ans))


# from math import *
# for l in range(1, 1000):
#     bit = ceil(log2(4090))
#     byte = ceil(l*bit/8)
#     if byte * 1876 > 184*2**10:
#         print(l)
#         break


# from ipaddress import *
# k = 0
# net = ip_network('115.192.0.0/255.192.0.0', 0)
# for ip in net:
#     b = f'{ip:b}'
#     if b.count('1') % 3 != 0:
#         k += 1
# print(k)


# x = 3*625**173 + 4*125**180 + 3*25**157 + 2*5**155 + 156
# k = 0
# while x > 0:
#     if x % 25 == 0:
#         k += 1
#     x //= 25
# print(k)



# def f(x):
#     return ((x&52!=0) and (x&36==0)) <= (x&a!=0)
# for a in range(0, 1000):
#     if all(f(x) == 1 for x in range(0, 1000)):
#         print(a)
#         break

# from functools import *
# @lru_cache(None)
# def f(n):
#     if n <= 5: return 1
#     return n + f(n-2)
# for i in range(5, 2200): f(i)
# print(f(2126)-f(2122))



# s = open('files/24_14510.txt').readline()
# for c in 'AEIOUY':s = s.replace(c, 'A')
# for c in 'QWRTPSDFGHJKLZXCVBNM': s = s.replace(c, 'B')
# l = k = 0
# m = 1209930123091231
# for r in range(len(s)):
#     if s[r-2] + s[r-1] + s[r] == 'BBA': k += 1
#     while k == 500:
#         m = min(m, r-l+1)
#         if s[l] + s[l+1] + s[l+2] == 'BBA': k -= 1
#         l += 1
# print(m)


# k = 0
# for s in open('files/09-35.txt'):
#     a = sorted([int(x) for x in s.split()])
#     a1 = [x for x in a if a.count(x) == 1]
#     if len(a) == len(a1) and a[0]*a[1] <= a[2]+a[3]+a[4]+a[5]+a[6]:
#         k += 1
# print(k)


# from itertools import *
# k = 0
# for x in product(sorted('ЧМСЕИАК'), repeat = 5):
#     s = ''.join(x)
#     k += 1
#     if s == 'ЧЕЧИК':
#         print(k)

# print(15061-1-9867)




# clA = [[], []]
# for s in open('files/27_A_21929.txt'):
#     x, y = [float(d) for d in s.replace(',', '.').split()]
#     if y > 10: 
#         clA[0].append([x, y])
#     if y < 10:
#         clA[1].append([x, y])
# clB = [[], [], []]
# for s in open('files/27_B_21929.txt'):
#     x, y = [float(d) for d in s.replace(',', '.').split()]
#     if y < 10:
#         clB[0].append([x, y])
#     if y > 10 and x > 17:
#         clB[1].append([x, y])
#     if y > 10 and x < 17:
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
# c1b = centr(clB[0])
# c2b = centr(clB[1])
# c3b = centr(clB[2])
# px1 = (c1a[0]+c2a[0])/2
# py1 = (c1a[1]+c2a[1])/2
# px2 = (c1b[0]+c2b[0] + c3b[0])/3
# py2 = (c1b[1]+c2b[1] + c3b[1])/3
# print(int(px1*10000), int(py1*10000))
# print(int(px2*10000), int(py2*10000))



# def f(s1, s2, m):
#     if s1 + s2 <= 100: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s1-3,s2-3,m-1), f(s1, s2//2, m-1), f(s1//2, s2, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# #print('19)', [s for s in range(53, 1000) if f(48, s, 2)])
# print('20)', [s for s in range(52, 1000) if not f(48, s, 1) and f(48, s, 3)])
# print('21)', [s for s in range(52, 1000) if not f(48, s, 2) and f(48, s, 4)])



# def f(c, e):
#     if c < e or c == 36: return 0
#     if c == e: return 1
#     if c > e: return f(c-3, e)+f(c-6, e) + f(c//2, e)
# print(f(86,53)*f(53,12))



# from itertools import *
# def f(x, y,z ,w):
#     return (x and (not y)) or (y == z) or w
# for a1, a2, a3, a4 in product([0, 1], repeat = 4):
#     table = [(a1, a2, 1, a3), (0, 0, 0, 1), (1, 0, a4, 1)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [0, 0, 0]:
#                 print(*p)


# a = [int(x) for x in open('files/17_18045.txt')]
# ab = len([x for x in a if 10 <= abs(x) <= 99])
# ans = []
# for i in range(len(a) - 1):
#     if int(str(a[i])[-1]) + int(str(a[i+1])[-1]) == ab:
#         ans.append(a[i] + a[i+1]) 
# print(len(ans), min(ans))



# from functools import *
# @lru_cache(None)
# def f(n):
#     if n < 43: return g(n+4)
#     return 2*f(n-2)-f(n-4) + 2
# @lru_cache(None)
# def g(n):
#     if n >= 11240: return q(n)
#     return g(n+3) + 2
# @lru_cache(None)
# def q(n):
#     if n < 21: return n+4
#     return q(n-4) + 2
# for i in range(21, 10000): q(i)
# for i in range(11240, 1, -1): g(i)
# for i in range(43, 24000): f(i)
# print(f(2026))


# from functools import *
# @lru_cache(None)
# def f(n):
#     if n >= 20: return f(n-4)+ 4620
#     return 8*(g(n-12) - 21)
# @lru_cache(None)
# def g(n):
#     if n >= 384242: return n/4 + 18
#     return 12 + g(n+41)
# for i in range(384242, 1, -1): g(i)
# for i in range(1, 915): f(i)
# print(f(913))



# s = open('files/24.txt').readline()
# m = 2
# for c in '02468': s = s.replace(c, '0')
# for c in '13579': s = s.replace(c, '1')
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r]
#         if c.count('F') > 76 or c[0] != '0' or c.count('0') > 1: break
#         if c.count('F') == 76 and c[0] == '0' and c.count('0') == 1:
#             m = max(m, len(c))
# print(m)



# s = open('files/24.txt').readline()
# m = 1000
# for c in '02468': s = s.replace(c, '0')
# for l in range(len(s)):
#     for r in range(l+m, l, -1):
#         c = s[l:r+1]
#         if c.count('W') == 36 and c[0] == '0' and '0' not in c[1:]:
#             m = min(m, len(c))
#         elif c.count('W') < 36 or c[0] != '0':
#             break
#     if l % 100000 == 0:
#         print(l)
# print(m)



# s = open('files/24.txt').readline().strip()
# m = 2
# for c in '02468': s = s.replace(c, '0')
# for l in range(len(s)):
#     if s[l] == '0':
#         for r in range(l + m, len(s)):
#             c = s[l:r]
#             if c.count('W') == 36 and c[1:].count('0') == 0:
#                 m = max(m, len(c))
#             elif c[1:].count('0') > 0 or c.count('W') > 36: break
# print(m)



# from re import *
# s = open('files/24_17563.txt').readline()
# nm = r'[789][0789]*|0'
# rg = rf'{nm}([-*]{nm})+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m))
# print(m)


def fact(x):
    d = []
    i = 2
    while i**2 < x:
        while x % i == 0:
            d.append(i)
            x //= i
        i += 1
    if x > 1:
        d.append(x)
    return sorted(d)
k = 0
for n in range(2900001, 10**10):
    if k == 5: break
    d = fact(n)
    if len(d) == 2:
        if str(d[0]).count('0') == 1 and str(d[-1]).count('0') == 1:
            print(n, d[-1])
            k += 1