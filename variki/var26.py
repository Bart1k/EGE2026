ans = []
for n in range(1, 1000):
    b = bin(n)[2:]
    if b.count('0') % 2 != 0:
        b += b[-2:]
    if b.count('0') % 2 == 0:
        b += bin(b.count('0'))[2:]
    r = int(b, 2)
    if r >= 1000:
        ans.append(n)
print(min(ans))



# from itertools import *
# k = 0
# for x in product('0123456789abcdef', repeat = 5):
#     s = ''.join(x)
#     am = [x for x in s if s.count(x) <= 2]
#     if s[0] != '0':
#         if len(am) == 5 and any(x in '149' for x in s):
#             k += 1
# print(k)



# from ipaddress import *
# ans = []
# net = ip_network('111.222.0.124/255.255.224.0', 0)
# for ip in net:
#     t = bin(int(ip))[2:].zfill(32)
#     if (t.count('0') * t.count('1')) % 2 != 0:
#         #print(ip)
#         print(111+222+31+255)


# for x in range(1, 2401):
#     t = 2**210 + 5*3**900 - 5**600 - x
#     k = 0
#     while t > 0:
#         if t % 7 == 6:
#             k += 1
#         t //= 7
#     if k == 85:
#         print(x)


# def f(x):
#     a = 100 <= x <= 200
#     b = 121 % x == 0 and x != 1 and x != 121
#     c = y % x == 0 and x != 1 and x != y
#     return c <= (a and not b)
# for y in range(1, 100000):
#     if any(y % x == 0 for x in range(2, y)):
#         if all(f(x) for x in range(1, 100000)):
#             print(y)
#             break

am = [x for x in range(1, 200) if 121 % x == 0 and x != 1 and x != 121]

print(am)

# from functools import *
# @lru_cache(None)
# def f(n):
#     return g(n) + g(n-1) + g(n-2) + g(n-3)
# @lru_cache(None)
# def g(n):
#     if n < 10: return n + 10
#     if n >= 10: return g(n-3) + 2
# for i in range(1, 3000):
#     g(i), f(i)
# print(g(2026) * f(2025))