# def f(x, y):
#     return (x > a) or (y > a) or (x + 2 * y < 80)
# for a in range(1000, 1, -1):
#     if all(f(x, y) for x in range(1, 1000) for y in range(1, 1000)):
#         print(a)
#         break


# from functools import *
# @lru_cache(None)
# def f(n):
#     return 3*g(n-3) + 7

# @lru_cache(None)
# def g(n):
#     if n <= 20: return n + 2
#     return g(n-3) + 1
# for i in range(1, 40000): f(i)
# for i in range(1, 10000): g(i)
# print(f(37811))


s = open('files/24_26549.txt').readline()

m = 0
c = ''
for r in range(len(s)):
    c += s[r]
    while c.count('2025') > 50: c = c[1:]
    if c.count('Y') >= 140 and c.count('2025') == 50 and c[-4]+c[-3]+c[-2]+c[-1]=='2025':
        m = max(m, len(c))
print(m)