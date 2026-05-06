# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if n % 2 != 0 and sum(map(int, b)) % 2 != 0:
#         b = '1'+ b
#     else:
#         b += '0'
#     r = int(b, 2)
#     if r < 100:
#         ans.append(n)
# print(max(ans))


# from itertools import *
# k = 0
# ans = []
# for x in product(sorted('ПОБЕДА'), repeat = 6):
#     s = ''.join(x)
#     k += 1
#     if s[0] == 'О' and len(set(s)) == len(s) and k % 2 == 0:
#         ans.append(k)
# print(max(ans))


# from ipaddress import *
# net = ip_network('202.71.92.91/255.255.192.0', 0)
# ans = []
# for ip in net.hosts():
#     a = [int(x) for x in str(ip).split('.')]
#     a1 = [x for x in a if x % 2 != 0]
#     if len(a1) == 2:
#         ans.append(ip)
# print(max(ans))


# x = 4*3125**2019 + 3*625**2020 - 2*125**2021 + 25**2022 - 4*5**2023 - 2024
# k = 0
# while x > 0:
#     if x % 25 > 10:
#         k += 1
#     x //= 25
# print(k)


# from functools import *
# @lru_cache(None)
# def f(n):
#     if n > 10000: return n
#     if n < 10001: return 5*f(n+3)
# for i in range(10001, 4500, -1):  f(i)
# print(f(4625)//f(4640))


# def f(s, m):
#     if s >= 512: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s+2, m-1), f(s+3, m-1), f(s+4, m-1), f(s+5, m-1), f(s*2, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(1, 512) if f(s, 2)])
# print('20)', [s for s in range(1, 512) if not f(s, 1) and f(s, 3)])
# print('19)', [s for s in range(1, 512) if not f(s, 2) and f(s, 4)])


def f(c, e, p):
    if c > e: 
        return 0
    if c == e: 
        return 1 if ('acb' in p or 'abc' in p or 'cab' in p or 'cba' in p) else 0
    if c < e: 
        return f(c+2, e, p + 'a') + f(c+5, e, p + 'b') + f(c*2, e, p + 'c')

print(f(7,23, '') * f(23,35, ''))