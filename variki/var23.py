s = open('files/24 (2).txt').readline()
for c in '13579': s = s.replace(c, '1')

l = m = k = 0
for r in range(len(s)):
    if s[r] == '1':
        l = r
        k = 0
    if s[r] == 'K':
        k += 1
    if s[l] == '1' and k == 40:
        m = max(m ,r-l+1)
print(m)





# def f(s, m):
#     if s <= 14: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s-4, m-1), f(s-7, m-1), f(s//2, m-1)]
#     return any(h) if (m-1) % 2 == 0 else all(h)
# print('19)', [s for s in range(15, 100) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(15, 100) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(15, 100) if not f(s, 2) and f(s, 4)])


# from sys import *
# def f(n):
#     if n >= 1:
#         return g(n-2) + 5
# def g(n):
#     if n < 8:
#         return n + 3
#     if n >= 8:
#         return g(n-1) + 2
# print(f(100))


# def f(x, y):
#     return (x*y<a) or (y >= x) or (x > 12)
# for a in range(1000, 1, -1):
#     if all(f(x, y) == 1 for x in range(1, 1000) for y in range(1, 1000)):
#         print(a)
#         break